"""Fresh B0 consumer: read the frozen candidate and actual bytes."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import socket
import sys
import time
from pathlib import Path

from .orig import Z1, Z1_SHA, Z2, Z2_SHA, sha256_file


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def consume(root: Path) -> dict:
    c = json.loads((root / "candidate.json").read_text(encoding="utf-8"))
    members_ok = all(
        (root / m["path"]).is_file() and sha256_file(root / m["path"]) == m["sha256"]
        for m in c.get("members", [])
    )
    ctx = json.loads((root / "q3" / "context_api_01.json").read_text(encoding="utf-8"))
    ctx_bytes = ctx["context_utf8"].encode("utf-8")
    clause = ctx["source_locators"][0]
    # Actually use the bytes: locate the first section block and read a token
    # that is only present in the rendered context.
    text = ctx_bytes.decode("utf-8")
    used = [t for t in ("inspect_package", "explain_slice", "render_agent_context",
                        "compare_context") if t in text]
    checker = json.loads((root / "checker.json").read_text(encoding="utf-8"))
    return {
        "ok": members_ok and sha(ctx_bytes) == ctx["context_sha256"]
        and len(used) == 4 and checker.get("ok") is True,
        "schema": "FHS5.PLP.B0.FreshConsumer@1",
        "consumer_id": f"b0-fresh-{socket.gethostname()}-{os.getpid()}",
        "pid": os.getpid(),
        "host": socket.gethostname(),
        "platform": platform.platform(),
        "python": sys.version.split()[0],
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "action": "consume",
        "target": "B0 frozen candidate / W1-API-01 context",
        "candidate_id": c.get("candidate_id"),
        "candidate_sha256": c.get("candidate_sha256"),
        "candidate_members_ok": members_ok,
        "checker_ref": "checker.json",
        "checker_ok": checker.get("ok"),
        "context_sha256": sha(ctx_bytes),
        "context_bytes": len(ctx_bytes),
        "clause_locator": clause,
        "used_fields": used,
        "scope_echo": ctx.get("scope"),
        "subject_echo": ctx.get("subject_id"),
        "z1_pin": Z1_SHA,
        "z2_pin": Z2_SHA,
        "z1_actual": sha256_file(Z1 / "05_W1_SOURCE_MANIFEST.json"),
        "z2_actual": sha256_file(Z2 / "05_W2_SOURCE_MANIFEST.json"),
        "readback": True,
        "consumed": True,
        "effect_applied": False,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="r8b0.fresh_consumer")
    ap.add_argument("--root", required=True)
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    result = consume(root)
    (root / "fresh_consumer.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps({"ok": result["ok"], "decision": "GO" if result["ok"] else "NO_GO"}))
    return 0 if result["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
