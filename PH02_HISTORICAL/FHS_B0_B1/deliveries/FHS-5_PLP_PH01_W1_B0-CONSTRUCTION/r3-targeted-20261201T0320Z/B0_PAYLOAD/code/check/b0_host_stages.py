#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Real CODEX-local host stage ledger for B0 (C6).

Drives W1/impl/host_facade.py with genuine evidence for the whole local
chain Selected -> Loaded -> Installed(REASONED_NA) -> Bound -> Invoked ->
ActualServed -> Consumed, plus the anti-upgrade negatives.  Other hosts stay
NOT_OBSERVED; the 21+9 denominator is untouched.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402

c.bootstrap()

import b0_g3_bridge as bridge  # noqa: E402
import g3pack  # noqa: E402
import host_facade as hf  # noqa: E402


def sha_bytes(b: bytes) -> str:
    return c.sha256_bytes(b)


def run(pack: str, out_dir: str, expect_sha: str, work_id: str) -> dict:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    led = hf.ledger()
    neg = {}
    steps = []

    # Selected
    hf.record(led, "CODEX", "Selected", {
        "host_id": "CODEX_NATIVE_LOCAL:" + os.environ.get("COMPUTERNAME", "unknown"),
        "version": f"python {platform.python_version()} / {platform.platform()}",
        "evidence_kind": "host_entry",
    })
    steps.append("Selected")

    # Loaded: real module files that were imported
    mod_files = []
    for mod in (bridge, g3pack, hf):
        mod_files.append({"module": mod.__name__, "file": getattr(mod, "__file__", None),
                          "sha256": c.sha256_file(mod.__file__) if getattr(mod, "__file__", None) else None})
    hf.record(led, "CODEX", "Loaded", {
        "slots": [m["module"] for m in mod_files],
        "loaded_sha256": c.canon_sha([(m["module"], m["sha256"]) for m in mod_files]),
        "evidence_kind": "module_load",
        "modules": mod_files,
    })
    steps.append("Loaded")

    # Installed: no install path on a native entry
    hf.record(led, "CODEX", "Installed", {
        "reason": "REASONED_NA_NATIVE_ENTRY",
        "evidence_kind": "reasoned_na",
        "note": "no installer/register step exists for a native local entry",
    })
    steps.append("Installed")

    # Bound: a real binding record that names entry, scope and pack pin
    binding = {
        "schema": "FHS5.PLP.B0.HostBinding@1",
        "host": "CODEX_NATIVE_LOCAL",
        "entry": str(Path(bridge.__file__).resolve()),
        "entry_sha256": c.sha256_file(bridge.__file__),
        "scope": "W1-NF-01",
        "pack_manifest_sha256": expect_sha,
        "bound_at": c.utc_now(),
    }
    bpath = out / "binding.json"
    c.write_json(bpath, binding)
    hf.record(led, "CODEX", "Bound", {
        "binding_ref": str(bpath), "binding_sha256": c.sha256_file(bpath),
        "scope": "W1-NF-01", "evidence_kind": "binding_receipt",
    })
    steps.append("Bound")

    # Invoked: real subprocess of the bridge inspect
    argv = [sys.executable, "-B", str(Path(bridge.__file__)), "inspect",
            "--pack", pack, "--expected-manifest-sha256", expect_sha,
            "--out", str(out / "invoke_receipt.json")]
    cp = subprocess.run(argv, capture_output=True, timeout=300)
    hf.record(led, "CODEX", "Invoked", {
        "argv": argv, "exit": cp.returncode,
        "stdout_sha256": sha_bytes(cp.stdout), "stderr_sha256": sha_bytes(cp.stderr),
        "evidence_kind": "process_invoke",
    })
    steps.append("Invoked")

    # ActualServed: render full context and write the served bytes
    exp = bridge.explain_slice(pack, "pi", None, expect_sha)
    ctx = bridge.render_agent_context(exp, "Codex")
    served = out / "served"
    served.mkdir(exist_ok=True)
    spath = served / "context.md"
    spath.write_text(ctx["context_utf8"], encoding="utf-8", newline="\n")
    served_sha = c.sha256_file(spath)
    hf.record(led, "CODEX", "ActualServed", {
        "served_bytes_sha256": served_sha,
        "scope_echo": ctx["scope_echo"],
        "served_at": c.utc_now(),
        "evidence_kind": "served_bytes",
        "served_path": str(spath), "served_bytes": spath.stat().st_size,
    })
    steps.append("ActualServed")

    # Consumed: fresh process reads the served bytes
    consumer = Path(__file__).with_name("b0_served_consumer.py")
    cid = "fresh-served-" + str(os.getpid()) + "-child"
    argv2 = [sys.executable, "-B", str(consumer), "--served", str(spath),
             "--out-dir", str(out / "consumed"), "--consumer-id", cid,
             "--out", str(out / "consumed_receipt.json")]
    cp2 = subprocess.run(argv2, capture_output=True, timeout=300)
    rec = json.loads((out / "consumed_receipt.json").read_text(encoding="utf-8")) \
        if (out / "consumed_receipt.json").is_file() else None
    if rec and rec.get("readback_verified"):
        hf.record(led, "CODEX", "Consumed", {
            "consumer_id": rec["consumer_id"],
            "consumed_sha256": rec["consumed_sha256"],
            "action": rec["action"],
            "readback_at": c.utc_now(),
            "evidence_kind": "consumer_receipt",
            "served_sha256": rec["served_sha256"],
        })
        steps.append("Consumed")

    # Negative controls
    def expect(fn):
        try:
            fn()
            return {"rejected": False}
        except Exception as exc:  # noqa: BLE001
            return {"rejected": True, "token": getattr(exc, "token", type(exc).__name__)}

    l2 = hf.ledger()
    hf.record(l2, "CODEX", "Selected", {"host_id": "x", "version": "y"})
    neg["skill_as_loaded"] = expect(lambda: hf.record(
        l2, "CODEX", "Loaded", {"slots": ["skill"], "loaded_sha256": "0" * 64,
                                "evidence_kind": "skill_bytes"}))
    def exit0_case():
        l3 = hf.ledger()
        hf.record(l3, "CODEX", "Selected", {"host_id": "x", "version": "y"})
        hf.record(l3, "CODEX", "Loaded", {"slots": ["m"], "loaded_sha256": "0" * 64})
        hf.record(l3, "CODEX", "Installed", {"reason": "REASONED_NA_NATIVE_ENTRY"})
        hf.record(l3, "CODEX", "Bound", {"binding_ref": "b", "scope": "s"})
        hf.record(l3, "CODEX", "Invoked", {"argv": ["x"], "exit": 0,
                                           "stdout_sha256": "0" * 64,
                                           "stderr_sha256": "0" * 64})
        hf.record(l3, "CODEX", "ActualServed", {"served_bytes_sha256": "0" * 64,
                                                "scope_echo": "s", "served_at": "t",
                                                "evidence_kind": "exit0"})

    neg["exit0_as_served"] = expect(exit0_case)
    l4 = hf.ledger()
    hf.record(l4, "CODEX", "Selected", {"host_id": "x", "version": "y"})
    hf.record(l4, "CODEX", "Loaded", {"slots": ["m"], "loaded_sha256": "0" * 64})
    neg["stage_out_of_order"] = expect(lambda: hf.record(
        l4, "CODEX", "ActualServed", {"served_bytes_sha256": "0" * 64,
                                      "scope_echo": "s", "served_at": "t"}))
    def hash_only_case():
        l5 = hf.ledger()
        hf.record(l5, "CODEX", "Selected", {"host_id": "x", "version": "y"})
        hf.record(l5, "CODEX", "Loaded", {"slots": ["m"], "loaded_sha256": "0" * 64})
        hf.record(l5, "CODEX", "Installed", {"reason": "REASONED_NA_NATIVE_ENTRY"})
        hf.record(l5, "CODEX", "Bound", {"binding_ref": "b", "scope": "s"})
        hf.record(l5, "CODEX", "Invoked", {"argv": ["x"], "exit": 0,
                                           "stdout_sha256": "0" * 64,
                                           "stderr_sha256": "0" * 64})
        hf.record(l5, "CODEX", "ActualServed", {"served_bytes_sha256": "0" * 64,
                                                "scope_echo": "s", "served_at": "t"})
        hf.record(l5, "CODEX", "Consumed", {"consumer_id": "c",
                                            "consumed_sha256": "0" * 64,
                                            "action": "a", "readback_at": "t",
                                            "evidence_kind": "hash_only"})

    neg["hash_as_consumed"] = expect(hash_only_case)
    neg["cross_host"] = expect(lambda: hf.cross_host_claim(led, "HERMES", "ActualServed"))

    return c.receipt(
        "FHS5.PLP.B0.HostStages@1",
        action="drive_seven_stage_local_ledger",
        work_id=work_id,
        host="CODEX_NATIVE_LOCAL",
        stages_observed=steps,
        ledger=led,
        negatives=neg,
        other_hosts={h: "NOT_OBSERVED" for h in ("GPT_CHAT", "GPT_WORK", "HERMES")},
        denominators={"host_cells_original": 21, "child_original": 9,
                      "this_run_cells": len(steps),
                      "note": "local CODEX slice only; 21+9 not shrunk"},
        invoke={"exit": cp.returncode, "stdout_sha256": sha_bytes(cp.stdout)},
        served={"path": str(spath), "sha256": served_sha,
                "scope_echo": ctx["scope_echo"]},
        consumed={"consumer_id": cid, "readback_verified": bool(rec and rec.get("readback_verified")),
                  "served_sha256": (rec or {}).get("served_sha256")},
        verdict=("PASS_LOCAL_ALL_SEVEN" if len(steps) == 7
                 and all(v.get("rejected") for v in neg.values()) else "PARTIAL"),
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", required=True)
    ap.add_argument("--expected-manifest-sha256", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--work-id", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        res = run(a.pack, a.out_dir, a.expected_manifest_sha256, a.work_id)
    except Exception as exc:  # noqa: BLE001
        c.emit({"result": "REJECT", "token": getattr(exc, "token", type(exc).__name__),
                "detail": str(exc)}, a.out)
        return 2
    c.emit(res, a.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
