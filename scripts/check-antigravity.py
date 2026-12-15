"""Check the Antigravity plugin.

    python3 scripts/check-antigravity.py

Antigravity's own check is `agy plugin validate --strict`; this repeats what it needs without
the CLI. plugin.json must pass Google's published schema (scripts/schemas/antigravity-v1-plugin.schema.json,
from https://antigravity.google/schemas/v1/plugin.json) and carry the fields a Marketplace
listing asks for. mcp_config.json must name each server by an https serverUrl (Antigravity
reads neither httpUrl nor sseUrl, and ignores .mcp.json in a native plugin). Every skill folder
needs a SKILL.md whose frontmatter names that folder, a description of at most 1,024
characters, and at most 24,000 bytes: Antigravity truncates a longer skill when it loads it.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGINS = [ 'antigravity/ccxt' ]
MARKETPLACE_FIELDS = ( 'name', 'displayName', 'description', 'version', 'logo', 'author', 'suggestedPrompts' )
SKILL_MAX_BYTES = 24000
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


def inside(directory, relative):
    base = os.path.realpath(os.path.join(ROOT, directory))
    target = os.path.realpath(os.path.join(base, relative))
    return os.path.commonpath([ base, target ]) == base


try:
    import jsonschema
except ImportError:
    sys.exit('pip install jsonschema to check the Antigravity manifest against its schema')

schema = load('scripts/schemas/antigravity-v1-plugin.schema.json')

for directory in PLUGINS:
    manifest_path = f'{directory}/plugin.json'
    manifest = load(manifest_path)
    if isinstance(manifest, dict) and schema is not None:
        for problem in jsonschema.Draft202012Validator(schema).iter_errors(manifest):
            error(manifest_path, f'{"/".join(str(p) for p in problem.path) or "(root)"}: {problem.message}')
        for field in MARKETPLACE_FIELDS:
            if not manifest.get(field):
                error(manifest_path, f'no {field} (the Marketplace listing needs it)')
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', str(manifest.get('name', ''))):
            error(manifest_path, f'name {manifest.get("name")!r} is not kebab-case')
        if not re.fullmatch(r'\d+\.\d+\.\d+', str(manifest.get('version', ''))):
            error(manifest_path, f'version {manifest.get("version")!r} is not x.y.z')
        logo = manifest.get('logo')
        if isinstance(logo, str) and not logo.startswith('https://'):
            if not inside(directory, logo) or not os.path.isfile(os.path.join(ROOT, directory, logo)):
                error(manifest_path, f'logo {logo} is not a file in the plugin')
    elif manifest is not None:
        error(manifest_path, 'is not a JSON object')
    if os.path.exists(os.path.join(ROOT, directory, '.mcp.json')):
        error(directory, '.mcp.json is ignored by Antigravity: declare servers in mcp_config.json')
    if not os.path.isfile(os.path.join(ROOT, directory, 'README.md')):
        error(directory, 'no README.md (the Marketplace listing needs it)')
    mcp_path = f'{directory}/mcp_config.json'
    mcp = load(mcp_path)
    servers = mcp.get('mcpServers') if isinstance(mcp, dict) else None
    if mcp is not None and (not isinstance(servers, dict) or not servers):
        error(mcp_path, 'no mcpServers')
    for name, server in (servers or {}).items() if isinstance(servers, dict) else []:
        if not isinstance(server, dict):
            error(mcp_path, f'server {name} is not an object')
            continue
        for key in ( 'httpUrl', 'sseUrl', 'type' ):
            if key in server:
                error(mcp_path, f'server {name}: Antigravity does not read {key}')
        if not str(server.get('serverUrl', '')).startswith('https://'):
            error(mcp_path, f'server {name} has no https serverUrl')
    skills = os.path.join(ROOT, directory, 'skills')
    names = sorted(n for n in os.listdir(skills) if os.path.isdir(os.path.join(skills, n))) if os.path.isdir(skills) else []
    if not names:
        error(directory, 'no skills')
    for name in names:
        skill = f'{directory}/skills/{name}/SKILL.md'
        try:
            with open(os.path.join(ROOT, skill), 'rb') as f:
                raw = f.read()
        except OSError:
            error(skill, 'missing')
            continue
        if len(raw) > SKILL_MAX_BYTES:
            error(skill, f'{len(raw)} bytes: Antigravity truncates a skill over {SKILL_MAX_BYTES}')
        text = raw.decode('utf-8', 'replace')
        front = re.match(r'---\n(.*?)\n---\n', text, re.S)
        if not front or not re.search(rf'^name: *{re.escape(name)} *$', front.group(1), re.M):
            error(skill, f'frontmatter does not name the skill {name!r}')
            continue
        description = re.search(r'^description: *(.+?)(?=^[\w-]+:|\Z)', front.group(1), re.M | re.S)
        length = len(description.group(1).strip()) if description else 0
        if not 1 <= length <= 1024:
            error(skill, f'description is {length} characters; Antigravity takes 1 to 1,024')

if errors:
    for message in errors:
        print(f'::error::{message}')
    sys.exit(1)
print('Antigravity plugin OK: ' + ', '.join(PLUGINS))
