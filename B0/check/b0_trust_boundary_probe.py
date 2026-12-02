#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Maker/Oracle/Checker/acceptance pin-detection boundary."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--accepted", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    acc = Path(args.accepted)
    z1 = Path(args.z1)
    out = Path(args.out)
    scratch = out / "scratch"
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)

    z1man = json.loads((z1 / "05_W1_SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
    oracle = next(a for a in z1man["assets"]
                  if a["path"] == "assets/oracles/W1-API-01.json")
    oracle_path = z1 / oracle["path"]
    oracle_ok = sha(oracle_path) == oracle["sha256"]
    mut_oracle = scratch / "oracle_mutated.json"
    mut_oracle.write_bytes(oracle_path.read_bytes() + b"\n")
    oracle_mutation_detected = sha(mut_oracle) != oracle["sha256"]

    seal = json.loads((acc / "SEAL.json").read_text(encoding="utf-8"))
    smap = {m["path"]: m for m in seal["members"]}
    receipt_path = acc / "B0_REINSTATEMENT_20261202.json"
    receipt_seal = smap["B0_REINSTATEMENT_20261202.json"]
    receipt_ok = sha(receipt_path) == receipt_seal["sha256"]
    mut_receipt = scratch / "receipt_mutated.json"
    r = json.loads(receipt_path.read_text(encoding="utf-8"))
    r["candidate"]["payload_manifest_sha256"] = "0" * 64
    mut_receipt.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
    receipt_mutation_detected = sha(mut_receipt) != receipt_seal["sha256"]

    checker_path = acc / "CHECKER_RECEIPT.json"
    checker_seal = smap["CHECKER_RECEIPT.json"]
    checker_ok = sha(checker_path) == checker_seal["sha256"]
    mut_checker = scratch / "checker_mutated.json"
    c = json.loads(checker_path.read_text(encoding="utf-8"))
    c["checks"][0]["ok"] = False
    mut_checker.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
    checker_mutation_detected = sha(mut_checker) != checker_seal["sha256"]

    result = {
        "schema": "FHS5.PLP.B0.TrustBoundary@1",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "z1_manifest_sha256": sha(z1 / "05_W1_SOURCE_MANIFEST.json"),
        "oracle_pin_ok": oracle_ok,
        "oracle_expected": oracle["sha256"],
        "oracle_mutation_detected": oracle_mutation_detected,
        "acceptance_pin_ok": receipt_ok,
        "acceptance_mutation_detected": receipt_mutation_detected,
        "checker_pin_ok": checker_ok,
        "checker_mutation_detected": checker_mutation_detected,
        "maker_self_sign": False,
        "note": "Detection boundary: frozen Oracle/acceptance/checker bytes are pinned; a Maker mutation changes the digest and fails the seal. This is not ACL/principal isolation.",
        "verdict": "PASS" if all([oracle_ok, oracle_mutation_detected, receipt_ok,
                                 receipt_mutation_detected, checker_ok,
                                 checker_mutation_detected]) else "FAIL",
    }
    shutil.rmtree(scratch, ignore_errors=True)
    (out / "TRUST_BOUNDARY_PROBE.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"],
                      "oracle": oracle_mutation_detected,
                      "acceptance": receipt_mutation_detected,
                      "checker": checker_mutation_detected}, ensure_ascii=False))
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
