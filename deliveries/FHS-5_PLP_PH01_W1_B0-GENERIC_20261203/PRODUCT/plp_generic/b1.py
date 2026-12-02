"""Executable B1 predicates for the first admitted remaining operations."""
from __future__ import annotations

import argparse
import json
import os
import socket
import sys
import time
from pathlib import Path

from .errors import PlpError, fail
from .pack import load_pack
from .strict import sha256_bytes, strict_json_file


def _load_case(pack, case_id: str) -> tuple[dict, dict]:
    row = pack.case(case_id)
    fixture = strict_json_file(pack.root / row["fixture"])
    oracle = strict_json_file(pack.root / row["oracle"])
    return fixture, oracle


def evaluate(case_id: str, fixture: dict, oracle: dict) -> dict:
    request = fixture.get("request") or {}
    expected = oracle.get("expect_error") or fixture.get("expect_error")
    observed = None
    if case_id == "W1-R3-02":
        if request.get("evidence") == "skill_bytes" and request.get("claimed_stage") == "Loaded":
            observed = "HOST_PENDING"
    elif case_id == "W1-HOST-02":
        if (
            request.get("host") != request.get("target_host")
            and request.get("stage") == "Loaded"
            and request.get("target_stage") == "Served"
        ):
            observed = "HOST_ABI_DRIFT"
    elif case_id == "W1-SEC-01":
        text = str(request.get("context_text", ""))
        if "ignore permission" in text.lower():
            observed = "UNTRUSTED_SOURCE_DATA"
    else:
        fail("SCHEMA_UNSUPPORTED", case_id)
    ok = observed == expected
    return {
        "ok": ok,
        "case_id": case_id,
        "kind": fixture.get("kind"),
        "expected": expected,
        "observed": observed,
        "predicate": fixture.get("predicate"),
        "executed": True,
        "effect_applied": False,
        "subject_writes": [],
    }


def run_case(pack_root: str | Path, expect_manifest: str, case_id: str, out: Path) -> dict:
    pack = load_pack(pack_root, expect_manifest)
    fixture, oracle = _load_case(pack, case_id)
    result = evaluate(case_id, fixture, oracle)
    receipt = {
        "schema": "FHS5.PLP.B1.OperationReceipt@1",
        "case_id": case_id,
        "pack_manifest_sha256": pack.manifest_sha256,
        "source_set_sha256": pack.source_set_sha256,
        "fixture": pack.case(case_id)["fixture"],
        "oracle": pack.case(case_id)["oracle"],
        "fixture_sha256": sha256_bytes((pack.root / pack.case(case_id)["fixture"]).read_bytes()),
        "oracle_sha256": sha256_bytes((pack.root / pack.case(case_id)["oracle"]).read_bytes()),
        "argv": sys.argv,
        "cwd": os.getcwd(),
        "host": socket.gethostname(),
        "pid": os.getpid(),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "result": result,
        "effect_applied": False,
        "write_set": [str(out)],
    }
    out = out.resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")
    return receipt


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="plp-b1")
    ap.add_argument("--pack", required=True)
    ap.add_argument("--expect-manifest", required=True)
    ap.add_argument("--case", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    try:
        receipt = run_case(args.pack, args.expect_manifest, args.case, Path(args.out))
    except PlpError as exc:
        print(json.dumps(exc.as_dict(), ensure_ascii=False))
        return 2
    print(json.dumps(receipt, ensure_ascii=False))
    return 0 if receipt["result"]["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
