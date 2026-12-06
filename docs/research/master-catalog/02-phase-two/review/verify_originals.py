"""Verify archived Phase II bytes without modifying the repository."""
import hashlib
import json
from pathlib import Path

phase = Path(__file__).resolve().parents[1]
repo = phase.parents[3]
index = json.loads((phase / "ORIGINAL_FILE_INDEX.json").read_text(encoding="utf-8"))
expected = {}
errors = []
for entry in index["files"]:
    rel = entry["path"]
    path = (repo / rel).resolve()
    if not path.is_relative_to(phase.resolve()) or rel in expected:
        errors.append(f"unsafe or duplicate path: {rel}")
        continue
    expected[rel] = entry
    if not path.is_file():
        errors.append(f"missing: {rel}")
        continue
    data = path.read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    if (len(data), hashlib.sha256(data).hexdigest(), blob) != (
        entry["bytes"], entry["sha256"], entry["git_blob_sha1"]
    ):
        errors.append(f"fingerprint mismatch: {rel}")
actual = {
    path.relative_to(repo).as_posix()
    for directory in ("outputs", "inputs/MUTAZ_PHASE2_KIT")
    for path in (phase / directory).rglob("*") if path.is_file()
}
errors.extend(f"unindexed original: {p}" for p in sorted(actual - set(expected)))
if len(expected) != 454:
    errors.append(f"expected 454 indexed originals, found {len(expected)}")
if errors:
    raise SystemExit("\n".join(errors))
print("PASS: 454 original files (404 output + 50 input), byte length, SHA-256 and Git blob SHA-1.")
