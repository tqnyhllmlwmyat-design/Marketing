import hashlib, json
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = json.load(open(root / "MANIFEST.json", encoding="utf-8"))
errors = 0
for item in manifest["files"]:
    p = root / item["path"]
    if not p.exists():
        print("MISSING:", item["path"])
        errors += 1
    elif hashlib.sha256(p.read_bytes()).hexdigest() != item["sha256"]:
        print("HASH MISMATCH:", item["path"])
        errors += 1
print(f"Verified {len(manifest['files'])} files; errors={errors}")
if errors:
    raise SystemExit(1)
