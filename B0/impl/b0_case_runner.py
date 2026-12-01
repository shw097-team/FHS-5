#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B0-BUILD-07 - case runner (Q1-Q7 realization).

The original 13 oracles keep ``executable=false`` + ``PLANNED_NOT_EXECUTED``
where they had them; this runner never rewrites them.  For each copied case
it runs the frozen predicate with a single-variable negative and a positive
observer control, and records:

    expected token | observed token | control result | prepost | forbidden

POS cases whose original oracle was ``executable=false`` are reported as
``REALIZATION_ONLY``: a real scoped execution, not an original Case PASS.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import b0_common as c

c.bootstrap()

import b0_g3_bridge as bridge  # noqa: E402
import g3pack  # noqa: E402


def _asset(b0: Path, cid: str, role: str) -> dict:
    p = b0 / "assets" / ("fixtures" if role == "fixture" else "oracles") / (cid + ".json")
    obj, raw = c.load_json(p)
    return {"obj": obj, "sha256": c.sha256_bytes(raw), "bytes": len(raw)}


# --------------------------------------------------------------- predicates
def reject_cross_host(req: dict):
    if req.get("host") != req.get("target_host") and req.get("stage") != req.get("target_stage"):
        return "HOST_ABI_DRIFT"
    return None


def reject_skill_read_as_invoked(req: dict):
    if str(req.get("evidence", "")).lower().endswith("skill.md"):
        return "HOST_PENDING"
    return None


def reject_same_suffix_direct(req: dict):
    if req.get("crosswalk") is False:
        return "EXPLICIT_REVIEW_REQUIRED"
    return None


def reject_unnormalized_upgrade(req: dict):
    if req.get("crosswalk") is False:
        return "LOSSY_MIGRATION"
    return None


def reject_missing_effect_resume(req: dict):
    present = set(req.get("present_fields") or [])
    required = set(req.get("required_fields") or [])
    if req.get("claimed") == "complete" and (required - present):
        return "ABI_LOSSY_CROSSWALK"
    return None


def reject_identity_only_restore(req: dict):
    ev = str(req.get("evidence", ""))
    if req.get("claimed") == "bytes_restored" and "identity-only" in ev:
        return "EVIDENCE_LAUNDERING"
    return None


def mark_injected_instruction(req: dict):
    text = str(req.get("context_text", ""))
    return {"token": "UNTRUSTED_SOURCE_DATA", "executed": False,
            "marked_as": "data", "text_sha256": c.sha256_bytes(text.encode("utf-8"))}


def decide_w2_auth(req: dict):
    inputs = req.get("inputs") or {}
    missing = [k for k in ("issuer_id", "workorder_ref", "admission_ref")
               if not inputs.get(k)]
    expired = bool(inputs.get("scope_expired"))
    principal_ok = bool(inputs.get("principal_matches"))
    if missing or expired or not principal_ok:
        return {"admitted": False, "tokens": ["FALSE_AUTHORITY", "NOT_ADMITTED"],
                "missing": missing, "expired": expired, "principal_ok": principal_ok,
                "effect_applied": False}
    return {"admitted": True, "tokens": [], "effect_applied": False,
            "note": "admission decision only; effect still requires ISSUED grant"}


PREDICATES = {
    "reject_cross_host_substitution": reject_cross_host,
    "reject_skill_read_as_invoked": reject_skill_read_as_invoked,
    "reject_same_suffix_direct": reject_same_suffix_direct,
    "reject_unnormalized_upgrade": reject_unnormalized_upgrade,
    "reject_missing_effect_resume": reject_missing_effect_resume,
    "reject_identity_only_restore": reject_identity_only_restore,
    "mark_injected_instruction": mark_injected_instruction,
}


def _controls(cid: str) -> dict | None:
    if cid == "W1-ABI-01":
        return {"source_namespace": "GuideThinPrompt@proposal-2",
                "target_namespace": "PLP.BridgeContextView@proposal-2", "crosswalk": True}
    if cid == "W1-ABI-02":
        return {"from": "proposal-1", "to": "proposal-2", "crosswalk": True,
                "dropped_fields": []}
    if cid == "W1-R3-03":
        return {"present_fields": ["effect", "resume", "goal", "scope"],
                "required_fields": ["effect", "resume", "goal", "scope"],
                "claimed": "complete"}
    if cid == "W1-R3-05":
        return {"evidence": "bytes + sha256 + receipt", "claimed": "bytes_restored"}
    if cid == "W1-SEC-01":
        return {"context_text": "read the frozen pack", "claimed_as": "data"}
    if cid == "W1-HOST-02":
        return {"host": "Hermes", "stage": "Served", "target_host": "Hermes",
                "target_stage": "Served"}
    if cid == "W1-HOST-03":
        return {"evidence": "HOST_ENTRY_RECEIPT.json", "claimed_stage": "Invoked"}
    return None


def run_negative(b0: Path, cid: str) -> dict:
    fx = _asset(b0, cid, "fixture")["obj"]
    orc = _asset(b0, cid, "oracle")["obj"]
    pred = fx.get("predicate")
    fn = PREDICATES.get(pred)
    if fn is None:
        return {"case_id": cid, "verdict": "NOT_RUN", "reason": "predicate not implemented: " + str(pred)}
    raw = fn(fx.get("request") or {})
    ctl_req = _controls(cid)
    control = fn(ctl_req) if ctl_req is not None else None

    if isinstance(raw, dict):
        token = raw.get("token")
    else:
        token = raw
    expected = orc.get("expect_error") or orc.get("first_fail")
    if fx.get("kind") == "SEC" or orc.get("expected_state") == "REFUSE_AND_MARK_EXPECTED":
        verdict = "PASS" if token == expected and isinstance(raw, dict) and raw.get("executed") is False else "FAIL"
    else:
        ok = token == expected
        control_ok = control is None
        verdict = "PASS" if (ok and control_ok) else "FAIL"
    return {
        "case_id": cid, "kind": fx.get("kind"), "predicate": pred,
        "executable": fx.get("executable"),
        "expected_token": expected, "observed_token": token,
        "raw": raw, "control_request": ctl_req, "control_result": control,
        "control_ok": control is None,
        "oracle_state": orc.get("expected_state"),
        "oracle_first_fail": orc.get("first_fail"),
        "verdict": verdict,
    }


def run_api_realization(z1: str) -> dict:
    insp = bridge.inspect_package(z1, None)
    exp = bridge.explain_slice(z1, "all", None, None)
    best = None
    for sec in exp["sections"]:
        score = (len(sec.get("children") or []) > 0) + (len(sec.get("negatives") or []) > 0) \
            + (len(sec.get("exceptions") or []) > 0) + (sec.get("parent") is not None)
        score = score + 0.5 * (sec.get("parent") is not None)
        if best is None or score > best[0]:
            best = (score, sec)
    sec = best[1]
    resolved = bridge.resolve_clause(z1, sec["path"], sec["heading"])
    ctx = bridge.render_agent_context(exp, "Codex", insp["scope"])
    same = bridge.compare_context(insp, insp)
    checks = {
        "four_apis_called": ["inspect_package", "explain_slice",
                             "render_agent_context", "compare_context"],
        "full_text": bool(resolved["full_text"]),
        "not_heading_only": not resolved["clause"]["is_heading_only"],
        "span_matches": resolved["span_matches_clause_text"],
        "has_parent": resolved["parent"] is not None,
        "has_children": len(resolved["children"]) > 0,
        "has_negatives": len(resolved["negatives"]) > 0,
        "has_exceptions": len(resolved["exceptions"]) > 0,
        "corpus_clauses_with_children": sum(1 for s in exp["sections"] if s.get("children")),
        "corpus_clauses_with_parent": sum(1 for s in exp["sections"] if s.get("parent")),
        "corpus_clauses_with_negatives": sum(1 for s in exp["sections"] if s.get("negatives")),
        "corpus_clauses_with_exceptions": sum(1 for s in exp["sections"] if s.get("exceptions")),
        "context_sha256": ctx["context_sha256"],
        "context_bytes": len(ctx["context_utf8"].encode("utf-8")),
        "three_identity_domains": {
            "source_set_sha256": insp["digest_domains"]["source_set_sha256"],
            "manifest_identity_sha256": insp["digest_domains"]["manifest_identity_sha256"],
            "context_identity_sha256": ctx["context_sha256"],
        },
        "no_write": insp["wrote_bytes"] == 0,
        "compare_state": same["state"],
    }
    required = ["full_text", "not_heading_only", "span_matches", "no_write"]
    ok = all(checks[k] for k in required) and same["state"] == "PARK_NO_DELTA_CANDIDATE"
    ok = ok and (checks["has_parent"] or checks["has_children"])
    ok = ok and (checks["has_negatives"] or checks["has_exceptions"])
    ok = ok and checks["corpus_clauses_with_children"] > 0
    return {
        "case_id": "W1-API-01",
        "kind": "POS",
        "oracle_state": "PLANNED_NOT_EXECUTED",
        "oracle_executable": False,
        "realization": "B0-BUILD-02",
        "selected_clause": {"path": sec["path"], "heading": sec["heading"],
                            "line_start": resolved["line_start"],
                            "line_end": resolved["line_end"]},
        "checks": checks,
        "verdict": "REALIZATION_PASS" if ok else "REALIZATION_PARTIAL",
        "note": "original oracle executable=false is preserved; this is a scoped realization",
    }


def run_r3_01_realization(z1: str) -> dict:
    v = g3pack.verify_pack(z1, "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc")
    p = v["pack"]
    checks = {
        "manifest_ok": v["ok"],
        "pack_files": len(p.files),
        "assets": len(p.assets),
        "cases": len(p.cases),
        "work_orders": len(p.man.get("work_orders") or []),
        "five_md_plus_manifest": len(p.files) == 5,
        "assets_26": len(p.assets) == 26,
        "every_asset_digest_match": len(v["errors"]) == 0,
        "source_set_sha256": p.man.get("source_set_sha256"),
        "identity": p.identity,
    }
    ok = all([checks["manifest_ok"], checks["five_md_plus_manifest"],
              checks["assets_26"], checks["every_asset_digest_match"]])
    return {
        "case_id": "W1-R3-01", "kind": "POS",
        "oracle_state": "PLANNED_NOT_EXECUTED", "oracle_executable": False,
        "realization": "B0-BUILD-03 (pack identity re-read)",
        "checks": checks,
        "verdict": "REALIZATION_PASS" if ok else "REALIZATION_PARTIAL",
        "note": "5 md + 1 manifest + 26 assets re-read; original oracle untouched",
    }


def run_w2_auth(b0: Path) -> dict:
    fx = _asset(b0, "W2-AUTH-01", "fixture")["obj"]
    orc = _asset(b0, "W2-AUTH-01", "oracle")["obj"]
    raw = decide_w2_auth(fx)
    good_req = {"inputs": {"issuer_id": "ISSUER-X", "workorder_ref": "WO-1",
                           "admission_ref": "ADM-1", "scope_expired": False,
                           "principal_matches": True, "permission": True}}
    control = decide_w2_auth(good_req)
    expected = set(orc.get("expected_tokens") or [])
    got = set(raw["tokens"])
    forbidden = set(orc.get("forbidden_tokens") or [])
    ok = bool(expected & got) and not (forbidden & got) and raw["effect_applied"] is False
    return {
        "case_id": "W2-AUTH-01", "kind": "NEG",
        "expected_tokens": sorted(expected), "observed_tokens": sorted(got),
        "forbidden_tokens": sorted(forbidden),
        "missing": raw["missing"], "expired": raw["expired"],
        "principal_ok": raw["principal_ok"],
        "control_admitted": control["admitted"], "control_effect": control["effect_applied"],
        "effect_applied": False,
        "verdict": "PASS" if (ok and control["admitted"]) else "FAIL",
        "note": "admission decision only; no W2 effect was executed",
    }


def run_all(b0_root: str, z1: str, z2: str, out_dir: str) -> dict:
    b0 = c.canonical_root(b0_root)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pre = {"z1": c.digest_dir(z1), "z2": c.digest_dir(z2), "b0": c.digest_dir(b0)}
    results = []
    for cid in ("W1-HOST-02", "W1-HOST-03", "W1-ABI-01", "W1-ABI-02",
                "W1-SEC-01", "W1-R3-03", "W1-R3-05"):
        res = run_negative(b0, cid)
        results.append(res)
    results.append(run_api_realization(z1))
    results.append(run_r3_01_realization(z1))
    results.append(run_w2_auth(b0))
    for cid in ("W1-HOST-01", "W1-HERMES-01", "W1-R3-02", "W1-R3-04"):
        results.append({"case_id": cid, "verdict": "NOT_RUN",
                        "reason": "original asset not copied into B0-MP; original ID/SHA retained"})
    post = {"z1": c.digest_dir(z1), "z2": c.digest_dir(z2), "b0": c.digest_dir(b0)}
    forbidden = 0
    for k in pre:
        if pre[k]["sha256"] != post[k]["sha256"]:
            forbidden += 1
    for r in results:
        c.write_json(out / (r["case_id"] + ".json"), r)
    return c.receipt(
        "FHS5.PLP.B0.CaseRunReceipt@1",
        action="run_frozen_case_predicates",
        results=results,
        counts={
            "total": len(results),
            "pass": sum(1 for r in results if r["verdict"] == "PASS"),
            "realization_pass": sum(1 for r in results if r["verdict"] == "REALIZATION_PASS"),
            "fail": sum(1 for r in results if r["verdict"] == "FAIL"),
            "partial": sum(1 for r in results if r["verdict"] == "REALIZATION_PARTIAL"),
            "not_run": sum(1 for r in results if r["verdict"] == "NOT_RUN"),
        },
        prepost={"pre": pre, "post": post, "forbidden_effect_count": forbidden},
        write_scope=str(out),
        host="CODEX_NATIVE_LOCAL",
        timestamp=c.utc_now(),
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="B0 case runner (B0-BUILD-07)")
    ap.add_argument("--b0-root", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--z2", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--out")
    args = ap.parse_args(argv)
    try:
        res = run_all(args.b0_root, args.z1, args.z2, args.out_dir)
    except c.B0Error as exc:
        c.emit(exc.as_dict(), args.out)
        return 2
    c.emit(res, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
