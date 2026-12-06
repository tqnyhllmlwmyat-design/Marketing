from pathlib import Path
import hashlib, json
root = Path(__file__).resolve().parent
m = json.loads((root / "SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
for f in m["files"]:
    b = (root / f["path"]).read_bytes()
    git_sha = hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
    assert git_sha == f["git_blob_sha1"], f["path"]
    assert hashlib.sha256(b).hexdigest() == f["sha256"], f["path"]
    print("PASS", f["path"], git_sha)
print("Verified", len(m["files"]), "files.")
