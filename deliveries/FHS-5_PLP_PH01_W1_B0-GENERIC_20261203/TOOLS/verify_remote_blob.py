import hashlib
import subprocess
import sys
from pathlib import Path

w, rev, rel = sys.argv[1], sys.argv[2], sys.argv[3]
blob = subprocess.check_output(["git", "-C", w, "cat-file", "blob", f"{rev}:{rel}"])
wt = (Path(w) / rel).read_bytes()
print("remote_blob_sha", hashlib.sha256(blob).hexdigest())
print("worktree_sha", hashlib.sha256(wt).hexdigest())
print("exact", blob == wt)
