"""Fail when a plugin's files changed since <base> but its version was not raised above <base>'s.

    python3 scripts/check-versions.py <base commit>

Claude Code and Grok only update an installed plugin when its version changes, so a change shipped
under an old version never reaches the people who installed it. Hermes follows a pinned
commit instead, but its packages are versioned the same way so every copy says what it holds.
"""
import json
import re
import subprocess
import sys

PLUGINS = {
    'claude/ccxt': 'claude/ccxt/.claude-plugin/plugin.json',
    'claude/ccxt-local': 'claude/ccxt-local/.claude-plugin/plugin.json',
    'chatgpt/ccxt': 'chatgpt/ccxt/plugin.json',
    'hermes/ccxt': 'hermes/ccxt/plugin.json',
    'hermes/ccxt-local': 'hermes/ccxt-local/plugin.json',
    'grok/ccxt': 'grok/ccxt/.grok-plugin/plugin.json',
    'antigravity/ccxt': 'antigravity/ccxt/plugin.json',
}


def git(*args):
    return subprocess.run(['git', *args], check=True, capture_output=True, text=True).stdout


def version_tuple(version, where):
    match = re.fullmatch(r'(\d+)\.(\d+)\.(\d+)', version or '')
    if not match:
        sys.exit(f'{where}: version {version!r} is not x.y.z')
    return tuple(int(x) for x in match.groups())


# Versions deliberately set back once, accepted even though they are not higher than base's:
# the plugins were reset to 0.0.1 for their first directory submissions (Dec 2026), and changes
# before the first directory submissions keep 0.0.1. Remove this once 0.0.1 is published in
# the plugin directories; any change after that must raise the version again.
RESETS = {
    'claude/ccxt/.claude-plugin/plugin.json': '0.0.1',
    'claude/ccxt-local/.claude-plugin/plugin.json': '0.0.1',
    'chatgpt/ccxt/plugin.json': '0.0.1',
}

base = sys.argv[1]
failed = False
for directory, manifest in PLUGINS.items():
    if not git('diff', '--name-only', base, 'HEAD', '--', directory).strip():
        continue
    try:
        before = json.loads(git('show', f'{base}:{manifest}')).get('version')
    except subprocess.CalledProcessError:
        print(f'{directory}: new plugin')
        continue
    after = json.load(open(manifest)).get('version')
    if RESETS.get(manifest) == after and version_tuple(after, manifest) <= version_tuple(before, f'{base}:{manifest}'):
        print(f'{directory}: {before} -> {after} (kept at the first-release version)')
        continue
    if version_tuple(after, manifest) <= version_tuple(before, f'{base}:{manifest}'):
        print(f'::error file={manifest}::{directory} changed but its version stayed {after} '
              f'(main has {before}); raise it, e.g. python3 scripts/bump-version.py {manifest}')
        failed = True
    else:
        print(f'{directory}: {before} -> {after}')
sys.exit(1 if failed else 0)
