"""Verify historical Phase I files without modifying the checkout."""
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
    p = (repo / rel).resolve()
    if not p.is_relative_to(phase.resolve()) or rel in expected:
        errors.append(f"unsafe or duplicate path: {rel}")
        continue
    expected[rel] = entry
    if not p.is_file():
        errors.append(f"missing: {rel}")
        continue
    data = p.read_bytes()
    git_blob = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    if (len(data), hashlib.sha256(data).hexdigest(), git_blob) != (
        entry["bytes"], entry["sha256"], entry["git_blob_sha1"]
    ):
        errors.append(f"fingerprint mismatch: {rel}")
actual = {p.relative_to(repo).as_posix() for group in ("outputs", "inputs/Marketing_AI_Research_Kit")
          for p in (phase / group).rglob("*") if p.is_file()}
errors.extend(f"unindexed original: {p}" for p in sorted(actual - set(expected)))
if len(expected) != 366:
    errors.append(f"expected 366 indexed originals, found {len(expected)}")
if errors:
    raise SystemExit("\n".join(errors))
print("PASS: 366 original files (357 output + 9 input), byte length, SHA-256 and Git blob SHA-1.")
