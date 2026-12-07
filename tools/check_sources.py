"""Verify acquired snapshots; does not contact providers or execute project code."""
import hashlib, json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
rows = json.loads((root / 'evidence/sources/git-manifest.json').read_text())
errors = []
for row in rows:
    path = root / row['local_path']
    expected = row.get('local_sha256', row['sha256'])
    if not path.is_file():
        errors.append('Missing snapshot: ' + row['local_path'])
    elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        errors.append('Hash mismatch: ' + row['local_path'])
coverage = json.loads((root / 'evidence/sources/manus/coverage.json').read_text())
for row in coverage:
    if not row['pagination_complete']: errors.append('Incomplete conversation: ' + row['task_id'])
    data = json.loads((root / ('evidence/sources/manus/' + row['task_id'] + '.json')).read_text())
    if len(data['messages']) != row['messages_retained']:
        errors.append('Message count mismatch: ' + row['task_id'])
print('\n'.join(errors) if errors else f'PASS: {len(rows)} Git snapshots; {len(coverage)} complete conversation acquisitions')
sys.exit(bool(errors))
