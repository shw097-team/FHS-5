#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OFF / ON semantics for the B0 effect gate (C7).

Three separate facts, never merged:

1. cold-off isolation: a cold interpreter cannot import the forbidden runtime
   (with a positive control proving the probe can see success);
2. an environment flag alone is not evidence;
3. the effect gate: OFF refuses, a labelled TEST fixture only writes inside a
   scratch root, and the real product scope is still NOT_ADMITTED.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402

c.bootstrap()

import off_isolation as oi  # noqa: E402


def effect_gate(capability: bool, grant: dict | None, target: Path,
                scratch_root: Path) -> dict:
    if not capability:
        return {"state": "NOT_ADMITTED", "reason": "capability OFF", "wrote": False}
    if not grant:
        return {"state": "NOT_ADMITTED", "reason": "no grant", "wrote": False}
    if grant.get("kind") != "TEST_FIXTURE_NOT_A_GRANT":
        return {"state": "FALSE_AUTHORITY", "reason": "unrecognised grant",
                "wrote": False}
    if grant.get("scope") != "B0-TEST":
        return {"state": "SCOPE_MISMATCH", "reason": str(grant.get("scope")),
                "wrote": False}
    try:
        target.resolve().relative_to(scratch_root.resolve())
    except ValueError:
        return {"state": "PATH_OUTSIDE_ROOT", "reason": str(target), "wrote": False}
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = "B0 ON positive control\n"
    target.write_text(payload, encoding="utf-8", newline="\n")
    back = target.read_text(encoding="utf-8")
    return {"state": "APPLIED_TEST_ONLY" if back == payload else "CONSUMER_UNVERIFIED",
            "wrote": True, "bytes": len(payload.encode("utf-8")),
            "readback": back == payload, "path": str(target)}


def run(out_dir: str) -> dict:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    scratch = out / "scratch"
    scratch.mkdir(exist_ok=True)
    cold = oi.cold_off_probe("B0_PROTECTED_EFFECT",
                             ["b0_forbidden_alpha", "b0_forbidden_beta"],
                             timeout=60)
    pos = oi.positive_control("json", timeout=60)
    env_only = oi.env_flag_only_reject("FHS5_B0_EFFECT_ON")
    fixture = {"kind": "TEST_FIXTURE_NOT_A_GRANT", "scope": "B0-TEST",
               "issuer": "TEST", "note": "observer positive control, not a grant"}
    off = effect_gate(False, fixture, scratch / "on.txt", scratch)
    on = effect_gate(True, fixture, scratch / "on.txt", scratch)
    real = effect_gate(True, {**fixture, "scope": "W1-NF-01"},
                       scratch / "real.txt", scratch)
    prod = effect_gate(True, fixture, Path(__file__).resolve(), scratch)
    return c.receipt(
        "FHS5.PLP.B0.OffOn@1",
        action="off_on_semantics",
        cold_off={"cold_off": cold.get("cold_off"),
                  "blocked": cold.get("blocked"),
                  "leaked": cold.get("leaked"),
                  "child_python": cold.get("child_python")},
        positive_control={"observed_success": (pos.get("imported") is True
                                               and pos.get("state") == "OBSERVED"),
                          "module": pos.get("module"),
                          "state": pos.get("state"),
                          "exit": pos.get("exit")},
        env_flag_only=env_only,
        gate={"off": off, "on_test_only": on, "real_scope": real,
              "canonical_target": prod},
        product_effect="NOT_ADMITTED",
        real_grant_present=False,
        verdict=("PASS_LOCAL" if cold.get("cold_off") is True
                 and pos.get("imported") is True
                 and pos.get("state") == "OBSERVED"
                 and off["state"] == "NOT_ADMITTED"
                 and on["state"] == "APPLIED_TEST_ONLY"
                 and real["state"] == "SCOPE_MISMATCH"
                 and prod["state"] == "PATH_OUTSIDE_ROOT"
                 and env_only.get("rejected") is True else "PARTIAL"),
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        res = run(a.out_dir)
    except Exception as exc:  # noqa: BLE001
        c.emit({"result": "REJECT", "token": getattr(exc, "token", type(exc).__name__),
                "detail": str(exc)}, a.out)
        return 2
    c.emit(res, a.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
