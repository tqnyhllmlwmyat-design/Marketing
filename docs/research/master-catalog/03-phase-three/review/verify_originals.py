"""Verify 499 archived text files and losslessly reconstruct the SQLite original."""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import zlib

phase = Path(__file__).resolve().parents[1]
repo = phase.parents[3]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--restore', action='store_true', help='Write the verified original SQLite file if absent; never overwrite.')
args = parser.parse_args()
index = json.loads((phase / 'ORIGINAL_FILE_INDEX.json').read_text(encoding='utf-8'))
parts = json.loads((phase / 'review/STAGING_PARTS.json').read_text(encoding='utf-8'))

def fingerprints(data):
    return (len(data), hashlib.sha256(data).hexdigest(),
            hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest())

def verify(data, item):
    if fingerprints(data) != (item['bytes'], item['sha256'], item['git_blob_sha1']):
        raise SystemExit('Fingerprint mismatch: ' + item['path'])

chunks = []
for item in parts['parts']:
    path = (repo / item['path']).resolve()
    if not path.is_relative_to((phase / 'review/staging-parts').resolve()):
        raise SystemExit('Invalid part path')
    data = path.read_bytes()
    verify(data, item)
    chunks.append(data)
decoder = zlib.decompressobj(-15)
database = decoder.decompress(b''.join(chunks), parts['original_bytes'] + 1)
if not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
    raise SystemExit('Invalid or incomplete original database stream')
original = (phase / parts['original_path']).resolve()
if original != (phase / 'outputs/staging/MUTAZ_PHASE3_STAGING.sqlite').resolve():
    raise SystemExit('Unexpected original database path')
if fingerprints(database) != (parts['original_bytes'], parts['original_sha256'], parts['original_git_blob_sha1']):
    raise SystemExit('Original database fingerprint mismatch')
seen = set()
for item in index['files']:
    path = (repo / item['path']).resolve()
    if path in seen or not path.is_relative_to((phase / 'outputs').resolve()):
        raise SystemExit('Duplicate or invalid original path: ' + item['path'])
    seen.add(path)
    verify(database if path == original else path.read_bytes(), item)
    if path == original and path.exists():
        verify(path.read_bytes(), item)
actual = {p.resolve() for p in (phase / 'outputs').rglob('*') if p.is_file()}
if len(seen) != 500 or original not in seen or actual - seen:
    raise SystemExit('Unexpected original file inventory')
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / 'verified.sqlite'
    path.write_bytes(database)
    with sqlite3.connect(path.as_uri() + '?mode=ro', uri=True) as con:
        if con.execute('PRAGMA integrity_check').fetchone() != ('ok',) or con.execute('PRAGMA foreign_key_check').fetchall():
            raise SystemExit('SQLite integrity or foreign key check failed')
if args.restore and not original.exists():
    with original.open('xb') as handle:
        handle.write(database)
    print('Restored:', original)
print('PASS: 500 original assets (499 direct files + exact reconstructed SQLite), 6 parts, SQLite integrity and foreign keys.')
