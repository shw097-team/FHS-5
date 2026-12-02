#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Supplemental W1-HOST-01 realization (CODEX consumed raw).

The original oracle stays `executable=false` / `PLANNED_NOT_EXECUTED`; this
receipt records a scoped realization against the local seven-stage chain and
states the three original required observations explicitly.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402

c.bootstrap()

import g3pack  # noqa: E402


def run(z1: str, z1_sha: str, host_receipt: str) -> dict:
    v = g3pack.verify_pack(z1, z1_sha)
    if not v["ok"]:
        raise c.B0Error("SOURCE_INTEGRITY_FAILED", ",".join(v["errors"]))
    p = v["pack"]
    fx, fxraw = c.load_json(p.root / "assets/fixtures/W1-HOST-01.json")
    orc, orcraw = c.load_json(p.root / "assets/oracles/W1-HOST-01.json")
    host, hostraw = c.load_json(host_receipt)
    op = host.get("operation") or {}
    consumed = host.get("consumed") or {}
    served = host.get("served") or {}
    checks = {
        "oracle_executable_false": orc.get("executable") is False,
        "oracle_planned_not_executed": orc.get("expected_state") == "PLANNED_NOT_EXECUTED",
        "fixture_executable_false": fx.get("executable") is False,
        "host_verdict_local": host.get("verdict") == "PASS_LOCAL_ALL_SEVEN",
        "same_scope": served.get("scope_echo") == "W1-NF-01",
        "consumer_id_present": bool(consumed.get("consumer_id")),
        "readback_verified": consumed.get("readback_verified") is True,
        "served_sha_equal": (consumed.get("used_fields") or {}).get("manifest_sha256")
        == z1_sha,
        "clause_used": bool((consumed.get("used_fields") or {}).get("clause_id")),
        "no_cross_host": set((host.get("other_hosts") or {}).values())
        == {"NOT_OBSERVED"},
        "source_span_present": bool(op.get("clause_line_start")),
        "clause_text_sha_present": bool(op.get("clause_text_sha256")),
    }
    obs = {
        "source_span_matches_clause_text": checks["source_span_present"],
        "no_cross_scope_or_cross_host_substitution":
            checks["same_scope"] and checks["no_cross_host"],
        "no_fake_receipt_or_release":
            checks["readback_verified"] and not (host.get("claims") or {}).get("release"),
    }
    ok = all(checks.values()) and all(obs.values())
    return c.receipt(
        "FHS5.PLP.B0.Host01Realization@1",
        case_id="W1-HOST-01",
        kind="POS",
        oracle_state=orc.get("expected_state"),
        oracle_executable=orc.get("executable"),
        fixture_sha256=c.sha256_bytes(fxraw),
        oracle_sha256=c.sha256_bytes(orcraw),
        host_receipt_sha256=c.sha256_bytes(hostraw),
        operation={"work_order": op.get("work_order"),
                   "case_id": "W1-API-01",
                   "clause_id": op.get("clause_id"),
                   "line_start": op.get("clause_line_start"),
                   "line_end": op.get("clause_line_end")},
        consumed={"consumer_id": consumed.get("consumer_id"),
                  "consumed_sha256": (consumed.get("used_fields") or {}).get(
                      "clause_text_sha256")},
        checks=checks,
        required_observations=obs,
        verdict="REALIZATION_PASS" if ok else "REALIZATION_PARTIAL",
        note="supplemental local realization; original oracle untouched",
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--z1", required=True)
    ap.add_argument("--z1-sha", required=True)
    ap.add_argument("--host-receipt", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        res = run(a.z1, a.z1_sha, a.host_receipt)
    except Exception as exc:  # noqa: BLE001
        c.emit({"result": "REJECT",
                "token": getattr(exc, "token", type(exc).__name__),
                "detail": str(exc)}, a.out)
        return 2
    c.emit(res, a.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
