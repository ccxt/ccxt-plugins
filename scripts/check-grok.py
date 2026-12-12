"""Check the Grok marketplace and the plugins it lists.

    python3 scripts/check-grok.py

Grok has no published schema for these files, so this checks what Grok Build needs to install a
plugin from this repository: .grok-plugin/marketplace.json lists each plugin by a local path that
stays inside the repository; each plugin has a .grok-plugin/plugin.json whose name matches its
entry and whose version is x.y.z; the files the manifest names exist; .mcp.json names a remote
server by URL; and every skill folder has a SKILL.md whose frontmatter names that folder.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []


def error(where, message):
    errors.append(f'{where}: {message}')


def load(path):
    try:
        with open(os.path.join(ROOT, path)) as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        error(path, f'cannot read: {e}')
        return None


def check_plugin(entry_name, directory):
    manifest_path = f'{directory}/.grok-plugin/plugin.json'
    manifest = load(manifest_path)
    if manifest is None:
        return
    if manifest.get('name') != entry_name:
        error(manifest_path, f'name {manifest.get("name")!r} is not the marketplace entry name {entry_name!r}')
    if not re.fullmatch(r'\d+\.\d+\.\d+', str(manifest.get('version', ''))):
        error(manifest_path, f'version {manifest.get("version")!r} is not x.y.z')
    if not manifest.get('description'):
        error(manifest_path, 'no description')
    logo = manifest.get('logo')
    if logo and not os.path.isfile(os.path.join(ROOT, directory, logo)):
        error(manifest_path, f'logo {logo} does not exist')
    mcp_path = f'{directory}/.mcp.json'
    mcp = load(mcp_path)
    if mcp is not None:
        servers = mcp.get('mcpServers')
        if not isinstance(servers, dict) or not servers:
            error(mcp_path, 'no mcpServers')
        else:
            for name, server in servers.items():
                if not str(server.get('url', '')).startswith('https://'):
                    error(mcp_path, f'server {name} has no https url')
    skills = os.path.join(ROOT, directory, 'skills')
    names = sorted(os.listdir(skills)) if os.path.isdir(skills) else []
    if not names:
        error(directory, 'no skills')
    for name in names:
        skill = f'{directory}/skills/{name}/SKILL.md'
        try:
            with open(os.path.join(ROOT, skill)) as f:
                text = f.read()
        except OSError:
            error(skill, 'missing')
            continue
        front = re.match(r'---\n(.*?)\n---\n', text, re.S)
        if not front or not re.search(rf'^name: *{re.escape(name)} *$', front.group(1), re.M):
            error(skill, f'frontmatter does not name the skill {name!r}')


market_path = '.grok-plugin/marketplace.json'
market = load(market_path)
if market is not None:
    for key in ('name', 'owner', 'plugins'):
        if key not in market:
            error(market_path, f'no {key}')
    for entry in market.get('plugins', []):
        name = entry.get('name', '')
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name):
            error(market_path, f'plugin name {name!r} is not kebab-case')
        source = entry.get('source')
        path = source if isinstance(source, str) else (source or {}).get('path')
        if not path:
            error(market_path, f'{name}: source has no local path')
            continue
        directory = os.path.normpath(path)
        if os.path.isabs(directory) or directory.startswith('..'):
            error(market_path, f'{name}: path {path} leaves the repository')
            continue
        check_plugin(name, directory)

for e in errors:
    print(f'::error::{e}')
if not errors:
    print('Grok marketplace and plugins are valid')
sys.exit(1 if errors else 0)
