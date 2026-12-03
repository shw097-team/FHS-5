"""A real Guide observation period: inspect -> explain -> render."""
from __future__ import annotations

import argparse
import json
import os
import socket
import time
from pathlib import Path

from . import bridge_orig
from .orig import Z1, Z1_SHA, sha256_file, zpack
from .strict import canonical_sha


def keys_for(case_id: str, repo_head: str | None = None) -> dict:
    pack, _ = zpack(Z1, Z1_SHA)
    ex = bridge_orig.explain_case(pack, case_id)
    world = [
        f"00_W1_PI_PD.md|{sha256_file(Z1 / '00_W1_PI_PD.md')}",
        f"03_W1_TQAEP.md|{sha256_file(Z1 / '03_W1_TQAEP.md')}",
        f"case|{case_id}|{ex['case']['line_sha256']}",
        f"oracle|{sha256_file(Z1 / 'assets/oracles' / f'{case_id}.json')}",
    ]
    return {
        "subject": pack.man["subject_id"],
        "scope": pack.man["scope"],
        "source_sha": pack.sha256,
        "repo_head": repo_head or os.environ.get("R8_REPO_HEAD", "UNBOUND"),
        "host_id": f"CODEX-local:{socket.gethostname()}",
        "policy_epoch": "UNBOUND",
        "oracle_sha": sha256_file(Z1 / "assets/oracles" / f"{case_id}.json"),
        "world_raw_sha": __import__("hashlib").sha256("\n".join(world).encode()).hexdigest(),
        "first_fail": "NONE",
    }


def observe(case_id: str, out: Path, run_id: str) -> dict:
    pack, _ = zpack(Z1, Z1_SHA)
    ins = bridge_orig.inspect_package(pack)
    ex = bridge_orig.explain_case(pack, case_id)
    ctx = bridge_orig.render_agent_context(pack, ex)
    ctx_path = out / "context.md"
    ctx_path.parent.mkdir(parents=True, exist_ok=True)
    ctx_path.write_bytes(ctx["context_utf8"].encode("utf-8"))
    keys = keys_for(case_id)
    world = [
        f"00_W1_PI_PD.md|{sha256_file(Z1 / '00_W1_PI_PD.md')}",
        f"03_W1_TQAEP.md|{sha256_file(Z1 / '03_W1_TQAEP.md')}",
        f"case|{case_id}|{ex['case']['line_sha256']}",
        f"oracle|{sha256_file(Z1 / 'assets/oracles' / f'{case_id}.json')}",
    ]
    receipt = {
        "schema": "FHS5.PLP.B0.Guide.Period@1",
        "period_id": run_id,
        "case_id": case_id,
        "keys": keys,
        "context_sha256": ctx["context_sha256"],
        "context_bytes": ctx["context_bytes"],
        "pid": os.getpid(),
        "host": socket.gethostname(),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "permission_state": "NONE_GRANTED",
        "work_order_issued": False,
        "world": world,
    }
    out.mkdir(parents=True, exist_ok=True)
    (out / "receipt.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")
    return receipt


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="r8b0.period")
    ap.add_argument("--case", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--run-id", required=True)
    args = ap.parse_args(argv)
    r = observe(args.case, Path(args.out), args.run_id)
    print(json.dumps({"ok": True, "period_id": r["period_id"],
                      "context_sha256": r["context_sha256"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
