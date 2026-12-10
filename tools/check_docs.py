"""Offline documentation checks only; never imports or runs historical Writer code. Skips app dependencies (node_modules) and the build output (web/)."""
import pathlib, re, sys
from urllib.parse import unquote
root = pathlib.Path(__file__).resolve().parents[1]
errors = []
for path in root.rglob('*'):
    if not path.is_file() or '.git' in path.parts or 'node_modules' in path.parts or path.parts[len(root.parts)] == 'web':
        continue
    try:
        text = path.read_text()
    except UnicodeDecodeError:
        continue
    if re.search(r'\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-(?:ant-)?[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{20,})\b', text):
        errors.append(f'{path.relative_to(root)}: credential-like string')
    if re.search(r'https?://\S*(?:Signature|X-Amz-Signature|Key-Pair-Id)=', text):
        errors.append(f'{path.relative_to(root)}: signed URL')
    if path.suffix != '.md' or 'evidence/sources' in str(path):
        continue
    for target in re.findall(r'\]\(([^)]+)\)', text):
        if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith('#'):
            continue
        target = unquote(target.split('#')[0].split(' "')[0])
        if target and not (path.parent / target).exists():
            errors.append(f'{path.relative_to(root)}: missing local link {target}')
for required in ['README.md', 'PROJECT.md', 'AGENTS.md', 'docs/handoffs/REPRISE-AGENT.md']:
    if not (root / required).is_file(): errors.append('Missing contract: ' + required)
print('\n'.join(errors) if errors else 'PASS: local links, root contracts, recognizable secrets and signed URLs')
sys.exit(bool(errors))
