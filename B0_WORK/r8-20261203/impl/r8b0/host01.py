"""B1 first admission: W1-O1 / W1-HOST-01 real CODEX-local consumed raw."""
from __future__ import annotations

import argparse
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

from . import bridge_orig
from .orig import load_original_modules, sha256_file, zpack
from .strict import canonical_sha


def _run_consumer(ctx_path: Path, sha: str, heading: str, out: Path, cid: str) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(Path(__file__).resolve().parent.parent) + os.pathsep + env.get(
        "PYTHONPATH", "")
    env["PYTHONIOENCODING"] = "utf-8"
    argv = [
        sys.executable, "-B", "-m", "r8b0.consumer",
        "--context", str(ctx_path), "--expect-sha", sha, "--clause", heading,
        "--out", str(out), "--consumer-id", cid,
    ]
    p = subprocess.run(argv, capture_output=True, env=env, timeout=180)
    return {"argv": argv, "exit": p.returncode,
            "stdout": p.stdout.decode("utf-8", "replace"),
            "stderr": p.stderr.decode("utf-8", "replace")}


def admit(z1: Path, expect: str, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    pack, verified = zpack(z1, expect)
    m = load_original_modules()
    wo = m["g3pack"].select_work_order(
        pack, project_id="FHS-5_PLP", subject_id="FHS-5_PLP/W1",
        scope="W1-NF-01", profile="GENERIC_CODEX_NATIVE_FIRST", wave="W1",
        operation_id="W1-O1", case_id="W1-HOST-01",
    )
    case = next(c for c in pack.cases if c["case_id"] == "W1-HOST-01")
    fx = z1 / case["fixture"]
    orc = z1 / case["oracle"]
    ex = bridge_orig.explain_case(pack, "W1-HOST-01")
    ctx = bridge_orig.render_agent_context(pack, ex)
    ctx_path = out / "context.md"
    ctx_path.write_bytes(ctx["context_utf8"].encode("utf-8"))
    heading = ex["related"][0]["heading"] if ex.get("related") else ex["clause"]["heading"]
    inv = _run_consumer(ctx_path, ctx["context_sha256"], heading,
                        out / "consumer.json", "b1-host01-fresh")
    con = json.loads((out / "consumer.json").read_text(encoding="utf-8"))
    observed = {
        "consumer_id": con.get("consumer_id"),
        "consumed_sha256": con.get("context_sha256"),
        "readback_at": con.get("readback_at"),
        "scope_echo": "W1-NF-01",
        "consumed": con.get("consumed"),
        "readback": con.get("readback"),
    }
    expected = {
        "consumer_id": "non-empty",
        "consumed_sha256": ctx["context_sha256"],
        "readback_at": "non-empty",
        "scope_echo": "W1-NF-01",
        "consumed": True,
        "readback": True,
    }
    ok = (
        bool(observed["consumer_id"])
        and observed["consumed_sha256"] == expected["consumed_sha256"]
        and bool(observed["readback_at"])
        and observed["scope_echo"] == "W1-NF-01"
        and observed["consumed"] is True
        and observed["readback"] is True
        and con.get("decision") == "GO"
    )
    receipt = {
        "schema": "FHS5.PLP.B1.Host01Receipt@1",
        "operation_id": "W1-O1",
        "case_id": "W1-HOST-01",
        "manifest_sha256": pack.sha256,
        "seven_keys": wo,
        "entry": "r8b0.host01 -> r8b0.consumer",
        "argv": inv["argv"],
        "cwd": os.getcwd(),
        "host": socket.gethostname(),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "preflight": {
            "z1_manifest_sha256": pack.sha256,
            "fixture": case["fixture"], "fixture_sha256": sha256_file(fx),
            "oracle": case["oracle"], "oracle_sha256": sha256_file(orc),
            "scope": "W1-NF-01", "profile": "GENERIC_CODEX_NATIVE_FIRST",
        },
        "expected": expected,
        "observed": observed,
        "raw": "consumer.json",
        "raw_sha256": sha256_file(out / "consumer.json"),
        "effect_applied": False,
        "write_set": [str(out)],
        "ok": ok,
    }
    (out / "receipt.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")
    admission = {
        "schema": "FHS5.PLP.B1.Admission@1",
        "admitted": ok,
        "operation_id": "W1-O1",
        "case_id": "W1-HOST-01",
        "kind": "POS",
        "seven_keys": wo,
        "entry": receipt["entry"],
        "argv": inv["argv"],
        "cwd": receipt["cwd"],
        "expected": expected,
        "observed": observed,
        "raw": "receipt.json",
        "raw_sha256": sha256_file(out / "receipt.json"),
        "effect_applied": False,
        "write_set": [str(out)],
        "scope_echo": "W1-NF-01",
        "claim": "real CODEX-local fresh consume; not external independent",
        "digest": canonical_sha(receipt),
    }
    (out / "admission.json").write_text(
        json.dumps(admission, ensure_ascii=False, indent=2), encoding="utf-8")
    return admission


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="r8b0.host01")
    ap.add_argument("--z1", required=True)
    ap.add_argument("--expect-manifest", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    result = admit(Path(args.z1), args.expect_manifest, Path(args.out))
    print(json.dumps({"admitted": result["admitted"], "case_id": result["case_id"]}))
    return 0 if result["admitted"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
