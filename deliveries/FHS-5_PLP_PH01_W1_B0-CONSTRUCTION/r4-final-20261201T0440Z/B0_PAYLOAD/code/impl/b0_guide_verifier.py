#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B0-BUILD-05 - Guide two-mode + nine-key verified pair (C4).

The original ``guide_nf.reconcile_guide_delta`` accepts ``original_verifier=None``
and then never verifies.  This wrapper refuses ``None``, re-hashes each
period's evidence, rejects caller booleans and single-period input, and only
reports a verified pair when both periods are independently produced records
under the same subject/scope.

It also exercises the two Guide modes (PACKAGE_FIRST / CONTEXT_AUGMENTED)
against real pack bytes.  No effect and no WorkOrder are ever issued.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
import uuid
from pathlib import Path

import b0_common as c

c.bootstrap()

import b0_g3_bridge as bridge  # noqa: E402
import guide_nf  # noqa: E402

NINE_KEYS = ["subject", "scope", "source_sha", "repo_head", "host_id",
             "policy_epoch", "oracle_sha", "world_raw_sha", "first_fail"]
MODES = {"PACKAGE_FIRST", "CONTEXT_AUGMENTED"}


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def make_context(pack_manifest_sha256: str, subject: str, scope: str,
                 repo_root: str, repo_head_file: str, host_id_file: str,
                 policy_file: str, oracle_file: str, world_raw_file: str,
                 first_fail: str) -> dict:
    return {
        "subject": subject,
        "scope": scope,
        "identity": {"subject_id": subject, "scope": scope},
        "pack_manifest_sha256": pack_manifest_sha256,
        "repo_root": repo_root,
        "repo_head_file": repo_head_file,
        "host_id_file": host_id_file,
        "policy_file": policy_file,
        "oracle_file": oracle_file,
        "world_raw_file": world_raw_file,
        "first_fail": first_fail,
    }


def make_period(ctx: dict, evidence: list[str]) -> dict:
    ev = []
    for p in evidence:
        path = Path(p)
        if not path.is_file():
            raise c.B0Error("DELTA_UNVERIFIED", f"evidence missing: {p}")
        ev.append({"path": str(path.resolve()), "sha256": c.sha256_file(path),
                   "bytes": path.stat().st_size})
    ctx = dict(ctx)
    ctx["period_evidence"] = ev
    ctx["period_id"] = uuid.uuid4().hex
    ctx["period_nonce"] = uuid.uuid4().hex
    ctx["period_produced_at"] = c.utc_now()
    ctx["period_pid"] = os.getpid()
    return {
        "schema": "FHS5.PLP.B0.GuidePeriod@1",
        "period_id": ctx["period_id"],
        "provenance": {
            "period_id": ctx["period_id"],
            "nonce": ctx["period_nonce"],
            "pid": ctx["period_pid"],
            "produced_at": ctx["period_produced_at"],
            "evidence": ev,
        },
        "caller_verified_absent": "caller_verified" not in ctx,
        "ctx": ctx,
    }


def _evidence_ok(period: dict) -> tuple[bool, list]:
    rows = ((period.get("provenance") or {}).get("evidence")) or []
    checked = []
    ok = bool(rows)
    for row in rows:
        p = Path(row.get("path"))
        if not p.is_file():
            checked.append({"path": str(p), "state": "MISSING"})
            ok = False
            continue
        got = c.sha256_file(p)
        match = got == row.get("sha256")
        checked.append({"path": str(p), "sha256": got, "recorded": row.get("sha256"),
                        "match": match})
        ok = ok and match
    return ok, checked


def _original_verifier(before_ctx: dict, after_ctx: dict) -> dict:
    """The real verifier handed to guide_nf.reconcile_guide_delta."""
    rows = []
    for side, ctx in (("A", before_ctx), ("B", after_ctx)):
        ev = ctx.get("period_evidence") or []
        if not ev:
            return {"verified": False, "reason": f"{side}: no evidence"}
        for row in ev:
            p = Path(row.get("path"))
            if not p.is_file() or c.sha256_file(p) != row.get("sha256"):
                return {"verified": False, "reason": f"{side}: evidence drift"}
            rows.append({"side": side, "path": str(p), "sha256": row.get("sha256")})
    if before_ctx.get("subject") != after_ctx.get("subject"):
        return {"verified": False, "reason": "subject differs"}
    if before_ctx.get("scope") != after_ctx.get("scope"):
        return {"verified": False, "reason": "scope differs"}
    return {"verified": True, "evidence": rows,
            "candidate_sha": before_ctx.get("pack_manifest_sha256"),
            "evidence_sha": c.canon_sha(rows)}


def verify_pair(a: dict, b: dict, original_verifier=None) -> dict:
    if original_verifier is None:
        return {"schema": "FHS5.PLP.B0.GuideVerifiedPair@1",
                "state": "DELTA_UNVERIFIED",
                "reason": "wrapper requires a real original verifier"}
    if not callable(original_verifier):
        return {"schema": "FHS5.PLP.B0.GuideVerifiedPair@1",
                "state": "DELTA_UNVERIFIED", "reason": "verifier not callable"}
    if not a or not b:
        return {"schema": "FHS5.PLP.B0.GuideVerifiedPair@1",
                "state": "DELTA_UNVERIFIED", "reason": "single period"}
    pa, pb = a.get("provenance") or {}, b.get("provenance") or {}
    if pa.get("period_id") and pa.get("period_id") == pb.get("period_id"):
        return {"schema": "FHS5.PLP.B0.GuideVerifiedPair@1",
                "state": "DELTA_UNVERIFIED", "reason": "same period id"}
    if pa.get("nonce") and pa.get("nonce") == pb.get("nonce"):
        return {"schema": "FHS5.PLP.B0.GuideVerifiedPair@1",
                "state": "DELTA_UNVERIFIED", "reason": "same nonce"}
    ea, rows_a = _evidence_ok(a)
    eb, rows_b = _evidence_ok(b)
    if not ea or not eb:
        return {"schema": "FHS5.PLP.B0.GuideVerifiedPair@1",
                "state": "DELTA_UNVERIFIED", "reason": "evidence not re-verifiable",
                "evidence": [rows_a, rows_b]}
    ka = guide_nf.produce_nine_keys(a.get("ctx") or {})
    kb = guide_nf.produce_nine_keys(b.get("ctx") or {})
    missing = [k for k in NINE_KEYS if ka.get(k) is None or kb.get(k) is None]
    if missing:
        return {"schema": "FHS5.PLP.B0.GuideVerifiedPair@1",
                "state": "DELTA_UNVERIFIED", "reason": "missing keys " + ",".join(missing)}
    if ka["subject"] != kb["subject"] or ka["scope"] != kb["scope"]:
        return {"schema": "FHS5.PLP.B0.GuideVerifiedPair@1",
                "state": "NEW_SUBJECT_REVIEW_REQUIRED",
                "nine_keys": {"A": ka, "B": kb}}
    delta = guide_nf.reconcile_guide_delta(a.get("ctx"), b.get("ctx"),
                                          original_verifier=original_verifier)
    out = {
        "schema": "FHS5.PLP.B0.GuideVerifiedPair@1",
        "state": delta.get("state"),
        "nine_keys": {"A": ka, "B": kb},
        "changed_keys": delta.get("changed_keys"),
        "delta": delta,
        "period_ids": [pa.get("period_id"), pb.get("period_id")],
        "evidence_checked": [rows_a, rows_b],
        "verified": delta.get("state") in ("PARK_NO_DELTA", "NEW_MATERIAL_EVIDENCE"),
        "independence_note": "same OS principal (B0-U05): AUTHOR_SELF_CHECK, not independent checker",
    }
    if delta.get("state") == "PARK_NO_DELTA":
        out["park_candidate"] = True
    return out


def guide_request(req: dict, pack: str, mode: str,
                  expect_sha: str | None) -> dict:
    if mode not in MODES:
        raise c.B0Error("MODE_UNKNOWN", mode)
    insp = bridge.inspect_package(pack, expect_sha)
    if req.get("subject_id") and req["subject_id"] != insp["subject_id"]:
        raise c.B0Error("SOURCE_IDENTITY_HOLD", "request subject != package subject")
    if req.get("scope") and req["scope"] != insp["scope"]:
        raise c.B0Error("CONTEXT_SCOPE_MISMATCH", "request scope != package scope")
    view = "start" if mode == "PACKAGE_FIRST" else "pi"
    exp = bridge.explain_slice(pack, view, None, expect_sha)
    ctx = bridge.render_agent_context(exp, target_host=req.get("target_host") or "Codex",
                                      scope=insp["scope"])
    evidence = {
        "manifest_sha256": insp["manifest_sha256"],
        "policy_epoch": req.get("policy_epoch"),
        "oracle_sha": req.get("oracle_sha"),
        "source_set_sha256": (insp.get("digest_domains") or {}).get("source_set_sha256"),
    }
    advice_ctx = {
        "mode": mode,
        "identity": {"subject_id": insp["subject_id"], "scope": insp["scope"]},
        "evidence": evidence,
    }
    advice = guide_nf.select_bounded_advice(advice_ctx, req)
    thin = guide_nf.render_thin_prompt(advice_ctx, advice)
    return c.receipt(
        "FHS5.PLP.B0.GuideRequestReceipt@1",
        action="guide_" + mode.lower(),
        target=req.get("target_host") or "Codex",
        mode=mode,
        subject=insp["subject_id"],
        scope=insp["scope"],
        manifest_sha256=insp["manifest_sha256"],
        context_sha256=ctx["context_sha256"],
        context_bytes=len(ctx["context_utf8"].encode("utf-8")),
        context_locators=len(ctx["source_locators"]),
        untrusted_markers=ctx["untrusted_markers"],
        advice=advice,
        thin=thin,
        permission_state="NONE_GRANTED",
        advice_is_grant=False,
        work_order_issued=False,
        effect=None,
        writes="none",
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="B0 Guide verifier (C4)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("make-period")
    a.add_argument("--ctx", required=True, help="JSON context file")
    a.add_argument("--evidence", nargs="+", required=True)
    a.add_argument("--out", required=True)
    b = sub.add_parser("verify-pair")
    b.add_argument("--a", required=True)
    b.add_argument("--b", required=True)
    b.add_argument("--no-verifier", action="store_true")
    b.add_argument("--out")
    d = sub.add_parser("guide-request")
    d.add_argument("--req", required=True)
    d.add_argument("--pack", required=True)
    d.add_argument("--mode", default="PACKAGE_FIRST")
    d.add_argument("--expected-manifest-sha256")
    d.add_argument("--out")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "make-period":
            ctx, _ = c.load_json(args.ctx)
            res = make_period(ctx, args.evidence)
            c.write_json(args.out, res)
            c.emit({"result": "OK", "period": args.out,
                    "period_id": res["period_id"],
                    "sha256": c.sha256_file(args.out)}, None)
            return 0
        if args.cmd == "verify-pair":
            a_, _ = c.load_json(args.a)
            b_, _ = c.load_json(args.b)
            res = verify_pair(a_, b_, None if args.no_verifier else _original_verifier)
        else:
            req, _ = c.load_json(args.req)
            res = guide_request(req, args.pack, args.mode,
                                args.expected_manifest_sha256)
    except c.B0Error as exc:
        c.emit(exc.as_dict(), getattr(args, "out", None))
        return 2
    c.emit(res, getattr(args, "out", None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
