#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CODEX-local seven-stage ledger bound to one named operation.

The operation is a real WorkOrder (`W1-D2` / `W1-API-01`) resolved to a real
clause.  Bound, Invoked, ActualServed and Consumed all carry the same
work_order/case/clause identities; the fresh consumer must parse and re-hash
the exact clause text, not just the manifest.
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

OP = {
    "api": "explain_slice",
    "response_terms": "children, NEG, Exception, missing, semantic_state",
    "failure_tokens": "SEMANTICS_ORIGINAL_READER_UNBOUND",
}


def sha_bytes(b: bytes) -> str:
    return c.sha256_bytes(b)


def run_typed(argv: list[str], timeout: int = 300) -> dict:
    r = subprocess.run(argv, capture_output=True, timeout=timeout)
    token = None
    detail = ""
    try:
        obj = json.loads(r.stdout.decode("utf-8"))
        token = obj.get("token")
        detail = obj.get("detail") or ""
    except Exception:  # noqa: BLE001 - the absence of a token is evidence
        pass
    return {
        "exit": r.returncode,
        "token": token,
        "detail": detail,
        "stdout_sha256": sha_bytes(r.stdout),
        "stderr_sha256": sha_bytes(r.stderr),
    }


def pick_clause(exp: dict) -> dict:
    best = None
    for s in exp["sections"]:
        score = (2 if s.get("negatives") else 0) + (1 if s.get("parent") else 0) \
            + (1 if s.get("children") else 0) + (1 if s.get("exceptions") else 0)
        if best is None or score > best[0]:
            best = (score, s)
    if not best or best[0] == 0:
        raise c.B0Error("BODY_RESOLVER_UNBOUND", "no clause with semantics")
    return best[1]


def run(pack: str, out_dir: str, expect_sha: str, work_id: str) -> dict:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    v = g3pack.verify_pack(pack, expect_sha)
    if not v["ok"]:
        raise c.B0Error("SOURCE_INTEGRITY_FAILED", ",".join(v["errors"]))
    p = v["pack"]
    wo = g3pack.select_work_order(
        p, project_id="FHS-5_PLP", subject_id="FHS-5_PLP/W1", scope="W1-NF-01",
        profile="GENERIC_CODEX_NATIVE_FIRST", wave="W1",
        operation_id="W1-D2", case_id="W1-API-01")
    exp = bridge.explain_slice(pack, "all", None, expect_sha)
    sec = pick_clause(exp)
    clause = bridge.resolve_clause(pack, sec["path"], sec["heading"], expect_sha)
    clause_text = clause["full_text"]
    clause_sha = sha_bytes(clause_text.encode("utf-8"))

    led = hf.ledger()
    neg = {}
    steps = []

    hf.record(led, "CODEX", "Selected", {
        "host_id": "CODEX_NATIVE_LOCAL:" + os.environ.get("COMPUTERNAME", "unknown"),
        "version": f"python {platform.python_version()} / {platform.platform()}",
        "evidence_kind": "host_entry",
    })
    steps.append("Selected")

    mod_files = []
    for mod in (bridge, g3pack, hf):
        f = getattr(mod, "__file__", None)
        mod_files.append({"module": mod.__name__, "file": f,
                          "sha256": c.sha256_file(f) if f else None})
    hf.record(led, "CODEX", "Loaded", {
        "slots": [m["module"] for m in mod_files],
        "loaded_sha256": c.canon_sha([(m["module"], m["sha256"]) for m in mod_files]),
        "evidence_kind": "module_load", "modules": mod_files,
    })
    steps.append("Loaded")

    hf.record(led, "CODEX", "Installed", {
        "reason": "REASONED_NA_NATIVE_ENTRY", "evidence_kind": "reasoned_na",
    })
    steps.append("Installed")

    binding = {
        "schema": "FHS5.PLP.B0.HostBinding@2",
        "host": "CODEX_NATIVE_LOCAL",
        "entry": str(Path(bridge.__file__).resolve()),
        "entry_sha256": c.sha256_file(bridge.__file__),
        "scope": "W1-NF-01",
        "pack_manifest_sha256": expect_sha,
        "work_order": wo,
        "case_id": "W1-API-01",
        "clause_id": clause["clause"]["clause_id"],
        "clause_path": clause["path"],
        "clause_heading": clause["clause"]["heading"],
        "clause_text_sha256": clause_sha,
        "bound_at": c.utc_now(),
    }
    bpath = out / "binding.json"
    c.write_json(bpath, binding)
    hf.record(led, "CODEX", "Bound", {
        "binding_ref": str(bpath), "binding_sha256": c.sha256_file(bpath),
        "scope": "W1-NF-01", "evidence_kind": "binding_receipt",
        "work_order": "W1-D2", "case_id": "W1-API-01",
    })
    steps.append("Bound")

    argv = [sys.executable, "-B", str(Path(bridge.__file__)), "clause",
            "--pack", pack, "--path", clause["path"],
            "--heading", clause["clause"]["heading"],
            "--expected-manifest-sha256", expect_sha,
            "--out", str(out / "invoke_clause.json")]
    cp = subprocess.run(argv, capture_output=True, timeout=300)
    if cp.returncode != 0:
        raise c.B0Error("HOST_ABI_DRIFT", "clause invoke failed")
    inv = c.load_json(out / "invoke_clause.json")[0]
    if inv.get("clause", {}).get("clause_id") != clause["clause"]["clause_id"]:
        raise c.B0Error("HOST_ABI_DRIFT", "invoke clause id drift")
    clause_text = inv["full_text"]
    clause_sha = sha_bytes(clause_text.encode("utf-8"))
    hf.record(led, "CODEX", "Invoked", {
        "argv": argv, "exit": cp.returncode,
        "stdout_sha256": sha_bytes(cp.stdout), "stderr_sha256": sha_bytes(cp.stderr),
        "evidence_kind": "process_invoke",
        "work_order": "W1-D2", "case_id": "W1-API-01",
        "clause_id": clause["clause"]["clause_id"],
    })
    steps.append("Invoked")

    exp_pi = bridge.explain_slice(pack, "pi", None, expect_sha)
    ctx = bridge.render_agent_context(exp_pi, "Codex")
    served_text = "\n".join([
        ctx["context_utf8"].rstrip(),
        "",
        "## NAMED OPERATION",
        "",
        f"- subject_id: {(p.identity or {}).get('subject_id')}",
        "- scope: W1-NF-01",
        f"- work_order: {wo['operation_id']}",
        f"- case_id: {wo['case_id']}",
        f"- clause_id: {clause['clause']['clause_id']}",
        f"- clause_text_sha256: {clause_sha}",
        f"- path: {clause['path']}",
        f"- line_start: {clause['line_start']}",
        f"- line_end: {clause['line_end']}",
        "",
        "## OPERATION EXPECTED",
        "",
        f"- api: {OP['api']}",
        f"- response_terms: {OP['response_terms']}",
        f"- failure_tokens: {OP['failure_tokens']}",
        "",
        "END OPERATION EXPECTED",
        "",
        "## CLAUSE TEXT",
        "",
        clause_text,
        "",
        "END CLAUSE TEXT",
        "",
    ])
    served = out / "served"
    served.mkdir(exist_ok=True)
    spath = served / "context.md"
    spath.write_text(served_text, encoding="utf-8", newline="\n")
    served_sha = c.sha256_file(spath)
    hf.record(led, "CODEX", "ActualServed", {
        "served_bytes_sha256": served_sha,
        "scope_echo": ctx["scope_echo"],
        "served_at": c.utc_now(),
        "evidence_kind": "served_bytes",
        "served_path": str(spath), "served_bytes": spath.stat().st_size,
        "work_order": "W1-D2", "case_id": "W1-API-01",
        "clause_id": clause["clause"]["clause_id"],
        "clause_text_sha256": clause_sha,
    })
    steps.append("ActualServed")

    consumer = Path(__file__).with_name("b0_served_consumer.py")
    cid = "fresh-served-" + str(os.getpid()) + "-child"
    argv2 = [sys.executable, "-B", str(consumer), "--served", str(spath),
             "--out-dir", str(out / "consumed"), "--consumer-id", cid,
             "--expected-served-sha", served_sha,
             "--out", str(out / "consumed_receipt.json")]
    cp2 = subprocess.run(argv2, capture_output=True, timeout=300)
    rec = json.loads((out / "consumed_receipt.json").read_text(encoding="utf-8")) \
        if (out / "consumed_receipt.json").is_file() else None
    if not rec or not rec.get("readback_verified"):
        raise c.B0Error("CONSUMER_UNVERIFIED", "served consumer failed")
    used = rec.get("used_fields") or {}
    if used.get("work_order") != "W1-D2" or used.get("case_id") != "W1-API-01" \
            or used.get("clause_id") != clause["clause"]["clause_id"] \
            or used.get("clause_text_sha256") != clause_sha:
        raise c.B0Error("CONSUMER_UNVERIFIED", "named semantics mismatch")
    hf.record(led, "CODEX", "Consumed", {
        "consumer_id": rec["consumer_id"],
        "consumed_sha256": rec["consumed_sha256"],
        "action": rec["action"],
        "readback_at": c.utc_now(),
        "evidence_kind": "consumer_receipt",
        "served_sha256": rec["served_sha256"],
        "work_order": used["work_order"], "case_id": used["case_id"],
        "clause_id": used["clause_id"],
        "clause_text_sha256": used["clause_text_sha256"],
    })
    steps.append("Consumed")

    # ---- negative controls
    def expect_inproc(fn):
        try:
            fn()
            return {"rejected": False}
        except Exception as exc:  # noqa: BLE001
            return {"rejected": True,
                    "token": getattr(exc, "token", type(exc).__name__),
                    "source": "typed_exception"}

    def typed_negative(name: str, obs: dict, expected: str) -> dict:
        return {
            "name": name,
            "exit": obs["exit"],
            "token": obs["token"],
            "expected_token": expected,
            "source": "child_stdout",
            "rejected": obs["exit"] != 0 and obs["token"] == expected,
            "stdout_sha256": obs["stdout_sha256"],
            "stderr_sha256": obs["stderr_sha256"],
        }

    bad = run_typed([sys.executable, "-B", str(Path(bridge.__file__)), "clause",
                     "--pack", pack, "--path", clause["path"],
                     "--heading", "NO-SUCH-HEADING-B0",
                     "--expected-manifest-sha256", expect_sha], timeout=120)
    neg["failed_invoke"] = typed_negative(
        "failed_invoke", bad, "BODY_RESOLVER_UNBOUND")

    stale = out / "served_stale.md"
    stale.write_bytes(spath.read_bytes() + b"\nSTALE\n")
    stale_obs = run_typed(
        [sys.executable, "-B", str(consumer), "--served", str(stale),
         "--out-dir", str(out / "stale"), "--consumer-id", cid,
         "--expected-served-sha", served_sha], timeout=120)
    neg["stale_served"] = typed_negative(
        "stale_served", stale_obs, "SERVED_STALE")

    bad_digest = out / "served_bad_digest.md"
    text = spath.read_text(encoding="utf-8").replace(
        f"- clause_text_sha256: {clause_sha}",
        "- clause_text_sha256: " + "0" * 64)
    bad_digest.write_text(text, encoding="utf-8", newline="\n")
    bad_digest_obs = run_typed(
        [sys.executable, "-B", str(consumer), "--served", str(bad_digest),
         "--out-dir", str(out / "baddigest"), "--consumer-id", cid],
        timeout=120)
    neg["wrong_digest_consumer"] = typed_negative(
        "wrong_digest_consumer", bad_digest_obs, "CONSUMER_UNVERIFIED")

    l2 = hf.ledger()
    hf.record(l2, "CODEX", "Selected", {"host_id": "x", "version": "y"})
    neg["skill_as_loaded"] = expect_inproc(lambda: hf.record(
        l2, "CODEX", "Loaded", {"slots": ["skill"], "loaded_sha256": "0" * 64,
                                "evidence_kind": "skill_bytes"}))
    l3 = hf.ledger()
    hf.record(l3, "CODEX", "Selected", {"host_id": "x", "version": "y"})
    hf.record(l3, "CODEX", "Loaded", {"slots": ["m"], "loaded_sha256": "0" * 64})
    hf.record(l3, "CODEX", "Installed", {"reason": "REASONED_NA_NATIVE_ENTRY"})
    neg["stage_out_of_order"] = expect_inproc(lambda: hf.record(
        l3, "CODEX", "ActualServed", {"served_bytes_sha256": "0" * 64,
                                      "scope_echo": "s", "served_at": "t"}))
    neg["cross_host"] = expect_inproc(
        lambda: hf.cross_host_claim(led, "HERMES", "ActualServed"))

    return c.receipt(
        "FHS5.PLP.B0.HostStages@2",
        action="drive_named_operation_through_seven_stages",
        work_id=work_id,
        host="CODEX_NATIVE_LOCAL",
        operation={
            "work_order": wo, "case_id": "W1-API-01",
            "clause_id": clause["clause"]["clause_id"],
            "clause_path": clause["path"],
            "clause_heading": clause["clause"]["heading"],
            "clause_text_sha256": clause_sha,
            "clause_line_start": clause["line_start"],
            "clause_line_end": clause["line_end"],
            "negatives": len(clause["negatives"]),
        },
        stages_observed=steps, ledger=led, negatives=neg,
        other_hosts={h: "NOT_OBSERVED" for h in ("GPT_CHAT", "GPT_WORK", "HERMES")},
        denominators={"host_cells_original": 21, "child_original": 9,
                      "this_run_cells": len(steps),
                      "note": "local CODEX slice only; 21+9 not shrunk"},
        invoke={"exit": cp.returncode, "stdout_sha256": sha_bytes(cp.stdout)},
        served={"path": str(spath), "sha256": served_sha,
                "scope_echo": ctx["scope_echo"],
                "clause_text_sha256": clause_sha},
        consumed={"consumer_id": cid,
                  "readback_verified": rec.get("readback_verified"),
                  "used_fields": used},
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
        c.emit({"result": "REJECT",
                "token": getattr(exc, "token", type(exc).__name__),
                "detail": str(exc)}, a.out)
        return 2
    c.emit(res, a.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
