#!/usr/bin/env python3
"""Offline verification of the supplied Git tree; no network, no credentials."""
import hashlib, json, sys
from pathlib import Path
root=Path(__file__).resolve().parent
m=json.loads((root/'SOURCE_MANIFEST.json').read_text(encoding='utf-8'))
snapshot=root/m['snapshot_path']
expected={x['path']:x for x in m['files']}
actual={p.relative_to(snapshot).as_posix() for p in snapshot.rglob('*') if p.is_file()}
errors=[]
if len(expected)!=m['file_count'] or len(m['files'])!=len(expected): errors.append('Manifest count/duplicate paths')
for path in sorted(set(expected)-actual): errors.append('Missing: '+path)
for path in sorted(actual-set(expected)): errors.append('Unexpected: '+path)
for path in sorted(set(expected)&actual):
    x=expected[path]; b=(snapshot/path).read_bytes()
    sha1=hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
    sha256=hashlib.sha256(b).hexdigest()
    if sha1!=x['git_blob_sha1'] or sha256!=x['sha256'] or len(b)!=x['bytes']: errors.append('Mismatch: '+path)
print(f'Snapshot: {m["develop_head"]}; files: {len(actual)}; expected: {len(expected)}')
for error in errors: print('FAIL:',error)
print('PASS' if not errors else 'FAIL')
sys.exit(bool(errors))
