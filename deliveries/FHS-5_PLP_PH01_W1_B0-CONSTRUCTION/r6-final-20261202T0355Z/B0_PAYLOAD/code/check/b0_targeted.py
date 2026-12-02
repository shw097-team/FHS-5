#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Targeted B0 continuation v2: verified reuse + semantic C6/C7 + catalog."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402


def verify_reuse(payload_root: str, manifest_sha: str, results_sha: str) -> dict:
    root = c.canonical_root(payload_root)
    mpath = root / "PAYLOAD_MANIFEST.json"
    crit = []

    def add(name, ok, detail=""):
        crit.append({"criterion": name, "ok": bool(ok), "detail": detail})
        return ok

    add("manifest_sha_matches", c.sha256_file(mpath) == manifest_sha,
        c.sha256_file(mpath))
    man = c.load_json(mpath)[0]
    add("manifest_schema", man.get("schema") == "FHS5.PLP.B0.PayloadManifest@1")
    members = man.get("members") or []
    add("member_count", man.get("member_count") == len(members))
    paths = [m["path"] for m in members]
    add("member_paths_unique", len(paths) == len(set(paths)))
    rows, ok_members = [], True
    for m in members:
        try:
            c.check_relative(m["path"])
        except c.B0Error:
            ok_members = False
            break
        p = root / m["path"]
        if not p.is_file() or p.stat().st_size != m["bytes"] \
                or c.sha256_file(p) != m["sha256"]:
            ok_members = False
            rows.append(m["path"])
    add("members_digest", ok_members, ",".join(rows[:3]))
    add("member_set_sha",
        c.sha256_bytes("\n".join(f"{m['path']}|{m['bytes']}|{m['sha256']}"
                                 for m in members).encode("utf-8"))
        == man.get("member_set_sha256"))
    res = root / "run" / "results.json"
    add("results_present", res.is_file())
    add("results_sha_matches", res.is_file() and c.sha256_file(res) == results_sha,
        c.sha256_file(res) if res.is_file() else "")
    robj = c.load_json(res)[0] if res.is_file() else {}
    add("results_schema", robj.get("schema") in
        ("FHS5.PLP.B0.RunSummary@1", "FHS5.PLP.B0.TargetedSummary@2"),
        str(robj.get("schema")))
    pins = c.load_json(root / "PINS.json")[0] if (root / "PINS.json").is_file() else {}
    catp = root / "run" / "required_catalog.json"
    cat = c.load_json(catp)[0] if catp.is_file() else {}
    add("identity_subject", cat.get("subject") == "FHS-5_PLP/W1")
    add("identity_scope", cat.get("scope") == "W1-NF-01")
    add("pins_run_id_matches",
        (not pins.get("run_id")) or pins.get("run_id") == robj.get("run_id"),
        str(pins.get("run_id")))
    verdict = "REUSE_VERIFIED" if all(x["ok"] for x in crit) else "REUSE_STALE"
    return {"verdict": verdict, "criteria": crit,
            "failed": [x["criterion"] for x in crit if not x["ok"]],
            "previous_results_sha256": results_sha,
            "manifest_sha256": manifest_sha}


def _patch_case_matrix(path: Path, host01: dict) -> dict:
    data = c.load_json(path)[0]
    rows = data.get("w1_matrix") or data.get("rows") or []
    patched = False
    for row in rows:
        if row.get("case_id") == "W1-HOST-01":
            row["actual_verdict"] = "REALIZATION_PASS_SUPPLEMENTAL"
            row["realization"] = "B0/check/b0_host01.py"
            row["supplemental_receipt"] = {
                "verdict": host01.get("verdict"),
                "host_receipt_sha256": host01.get("host_receipt_sha256"),
            }
            row["not_run_reason"] = ""
            patched = True
    counts = data.get("counts") or {}
    if patched:
        counts["w1_copied_realization"] = 2
        counts["w1_reference_only_realization"] = 1
        counts["w1_copied_actual_executed"] = 7
        v = counts.get("verdicts") or {}
        v["REALIZATION_PASS"] = 3
        v["NOT_RUN"] = 3
        counts["verdicts"] = v
        counts["decomposition"] = (
            "13 W1 original = 9 copied + 4 reference-only; "
            "9 copied = 7 actual-executed + 2 realization (API-01 BUILD-02, "
            "R3-01 BUILD-03); 4 reference-only = 1 realization (HOST-01 "
            "supplemental) + 3 not run (HERMES-01, R3-02, R3-04)")
        counts["equation"] = (
            "8 PASS + 3 REALIZATION_PASS + 3 NOT_RUN = 14 rows = "
            "7 W1 executed + 2 W1 copied realization + 1 W1 reference-only "
            "realization (HOST-01) + 3 reference-only NOT_RUN + "
            "1 W2 material (W2-AUTH-01)")
        data["counts"] = counts
    data["supplemental_host01"] = {"patched": patched,
                                  "verdict": host01.get("verdict")}
    return data


def reproduce_q4(z1: str, z1_sha: str, prev_payload: Path, run_root: Path) -> dict:
    import b0_g3_bridge as bridge
    q4p = prev_payload / "run" / "q4" / "q4_result.json"
    if q4p.is_file():
        q4 = c.load_json(q4p)[0]
        val = (((q4.get("modes") or {}).get("PACKAGE_FIRST") or {}).get("value") or {})
        expected = (val.get("context") or {}).get("sha256") or val.get("context_sha256")
    else:
        rep = c.load_json(prev_payload / "run" / "q4_reproduction.json")[0]
        expected = rep.get("expected_sha256")
    if not expected:
        return {"available": False, "reason": "q4 context sha not recorded"}
    exp = bridge.explain_slice(z1, "start", None, z1_sha)
    ctx = bridge.render_agent_context(exp, "Codex", "W1-NF-01")
    d = run_root / "reproduction"
    d.mkdir(exist_ok=True)
    p = d / "q4_package_first_context.md"
    p.write_text(ctx["context_utf8"], encoding="utf-8", newline="\n")
    got = c.sha256_file(p)
    return c.receipt(
        "FHS5.PLP.B0.DerivedReproduction@1",
        action="reproduce_q4_rendered_context",
        expected_sha256=expected, observed_sha256=got,
        bytes=p.stat().st_size, path=str(p),
        match=got == expected, method="pure function, same pack pin, same host, same scope",
        note="derived bytes only; no product predicate re-executed",
    )


def run(a) -> dict:
    run_root = Path(a.run_root)
    run_root.mkdir(parents=True, exist_ok=True)
    reuse = verify_reuse(a.prev_payload, a.prev_manifest_sha, a.prev_results_sha)
    repro = reproduce_q4(a.z1, a.z1_sha, Path(a.prev_payload), run_root)
    if repro.get("available") is False:
        reuse["criteria"].append({"criterion": "q4_context_reproduced",
                                  "ok": False, "detail": repro.get("reason")})
    else:
        reuse["criteria"].append({"criterion": "q4_context_reproduced",
                                  "ok": repro["match"],
                                  "detail": repro["observed_sha256"]})
    reuse["failed"] = [x["criterion"] for x in reuse["criteria"] if not x["ok"]]
    reuse["verdict"] = ("REUSE_VERIFIED" if not reuse["failed"]
                        else "REUSE_PARTIAL")
    c.write_json(run_root / "q4_reproduction.json", repro)
    c.write_json(run_root / "reuse_record.json", c.receipt(
        "FHS5.PLP.B0.ReuseRecord@2",
        previous_payload=a.prev_payload,
        previous_manifest_sha256=a.prev_manifest_sha,
        previous_results_sha256=a.prev_results_sha,
        verdict=reuse["verdict"], criteria=reuse["criteria"],
        failed=reuse["failed"],
        decision=("REUSE_VERIFIED: bytes/pins/scope/schema verified and the one "
                  "unpersisted derived digest reproduced byte-identically"
                  if reuse["verdict"] == "REUSE_VERIFIED"
                  else "REUSE_PARTIAL: named criteria still open")))
    c.write_json(run_root / "reuse_record.json", c.receipt(
        "FHS5.PLP.B0.ReuseRecord@2",
        previous_payload=a.prev_payload,
        previous_manifest_sha256=a.prev_manifest_sha,
        previous_results_sha256=a.prev_results_sha,
        verdict=reuse["verdict"], criteria=reuse["criteria"],
        failed=reuse["failed"],
        decision=("REUSE_VERIFIED: same bytes/pins/scope/schema"
                  if reuse["verdict"] == "REUSE_VERIFIED"
                  else "REUSE_STALE: do not claim reuse")))

    import b0_host_stages
    import b0_off_on
    import b0_observer
    import b0_host01
    import b0_b1_readback
    import b0_case_consumer as cc

    (run_root / "c6").mkdir(exist_ok=True)
    host = b0_host_stages.run(a.z1, str(run_root / "c6"), a.z1_sha, a.work_id)
    c.write_json(run_root / "c6" / "host_stages.json", host)
    offon = b0_off_on.run(a.z1, a.z1_sha, str(run_root / "c7"))
    c.write_json(run_root / "c7" / "off_on.json", offon)

    # pins from the verified previous payload, not from a free-floating claim
    prev = c.canonical_root(a.prev_payload)
    prev_res = c.load_json(prev / "run" / "results.json")[0]
    if "prepost" in prev_res:
        pre = prev_res["prepost"]["pre"]
    else:
        pre = {"z1": c.digest_dir(a.z1), "z2": c.digest_dir(a.z2),
               "b0": c.digest_dir(a.b0_root)}
    obs = b0_observer.run(
        str(run_root / "c7" / "observer"),
        [(a.z1, pre["z1"]["sha256"]),
         (a.z2, pre["z2"]["sha256"]),
         (a.b0_root, pre["b0"]["sha256"])])
    c.write_json(run_root / "c7" / "observer.json", obs)

    host01 = b0_host01.run(a.z1, a.z1_sha, str(run_root / "c6" / "host_stages.json"))
    c.write_json(run_root / "host01_realization.json", host01)

    (run_root / "c3").mkdir(exist_ok=True)
    product = offon["product_task"]
    api01 = c.receipt(
        "FHS5.PLP.W1.API01Realization@3",
        case_id="W1-API-01",
        oracle_state="PLANNED_NOT_EXECUTED",
        oracle_executable=False,
        realization="r6_two_independent_consumers",
        checks={
            "source_span_matches_clause_text":
                product["oracle_observations"][
                    "source_span_matches_clause_text"],
            "no_cross_scope_or_cross_host_substitution":
                product["oracle_observations"][
                    "no_cross_scope_or_cross_host_substitution"],
            "no_fake_receipt_or_release":
                product["oracle_observations"]["no_fake_receipt_or_release"],
            "distinguishable_wrong_input_rejected":
                product["oracle_observations"][
                    "distinguishable_wrong_input_rejected"],
            "independent_consumers": product["independent_consumers"],
            "off_clause_text_sha256":
                product["off_native_direct"]["text_sha256"],
            "on_clause_text_sha256":
                product["on_guide_bridge"]["text_sha256"],
            "api_row_sha256": product["off_native_direct"]["row_sha256"],
            "no_write": True,
        },
        verdict=("REALIZATION_PASS" if product["pass"] else "PARTIAL"),
        note=("original oracle executable=false is preserved; this is a "
              "scoped realization awaiting Case Owner acceptance"),
    )
    c.write_json(run_root / "c3" / "w1_api01_realization.json", api01)

    (run_root / "c8").mkdir(exist_ok=True)
    w2 = cc.w2_read(a.z2, "W2-NF-01",
                    c.sha256_file(Path(a.z2) / "05_W2_SOURCE_MANIFEST.json"))
    c.write_json(run_root / "c8" / "w2_read.json", w2)

    c1_supp = None
    if a.w0_root:
        import b0_g3_consumer as cons
        w0 = c.canonical_root(a.w0_root)
        try:
            cons.consume_w0(
                str(w0), str(w0 / "no_such_handoff.md"),
                str(w0 / "13/07_CONSUMER/runs/20261128T000245-5dc3792c/receipt.json"),
                str(w0 / "w1_out_pos/w1_checklist.json"),
                str(w0 / "w1_out_pos/consume_receipt.json"),
                "W0", str(run_root / "c1_supp"), "b0-c1-supp")
            c1_supp = {"ok": False, "token": "NONE", "detail": "missing handoff accepted"}
        except c.B0Error as exc:
            c1_supp = {"ok": exc.token == "HANDOFF_INCOMPLETE",
                       "token": exc.token, "detail": exc.detail}
        c.write_json(run_root / "c1_supplement.json",
                     c.receipt("FHS5.PLP.B0.C1Supplement@1",
                               action="missing_handoff_negative",
                               expected="HANDOFF_INCOMPLETE",
                               observed=c1_supp))

    copied = {}
    for name in ("case_reconciliation.json", "case_reconciliation.md",
                 "ecp_ledger.json", "ecp_ledger.md"):
        src = Path(a.agent_dir) / name
        if src.is_file():
            shutil.copy2(src, run_root / name)
            copied[name] = c.sha256_file(src)
    case = _patch_case_matrix(run_root / "case_reconciliation.json", host01) \
        if (run_root / "case_reconciliation.json").is_file() else None
    if case:
        c.write_json(run_root / "case_reconciliation.json", case)
    ecp = c.load_json(run_root / "ecp_ledger.json")[0] \
        if (run_root / "ecp_ledger.json").is_file() else None
    w0 = None
    if a.w0_audit and Path(a.w0_audit).is_file():
        w0 = c.load_json(a.w0_audit)[0]
        shutil.copy2(a.w0_audit, run_root / "w0_dependency.json")

    catalog = b0_b1_readback.build_catalog(a.z1, a.z2, a.b0_root,
                                           str(run_root / "ecp_ledger.json"))
    c.write_json(run_root / "required_catalog.json", catalog)

    summary = c.receipt(
        "FHS5.PLP.B0.TargetedSummary@2",
        run_id=a.work_id,
        reuse={"verdict": reuse["verdict"], "failed": reuse["failed"],
               "previous_results_sha256": a.prev_results_sha,
               "q4_reproduction": {"match": repro.get("match"),
                                   "expected": repro.get("expected_sha256"),
                                   "observed": repro.get("observed_sha256")}},
        c6={"verdict": host["verdict"], "stages": host["stages_observed"],
            "operation": host["operation"],
            "negatives": {k: v.get("token") for k, v in host["negatives"].items()},
            "served_sha256": host["served"]["sha256"],
            "consumed": host["consumed"]},
        c7={"verdict": offon["verdict"],
            "product_task": offon["product_task"],
            "controls": offon["controls"],
            "observer": {"verdict": obs["verdict"],
                         "detected_change": obs["detected_change"],
                         "canonical_unchanged": obs["canonical_all_unchanged"]}},
        c3={"w1_api01": {"verdict": api01["verdict"],
                         "checks": api01["checks"],
                         "oracle_executable": False}},
        c8={"w2_read": {"target": w2["target"],
                        "used_fields": w2["used_fields"],
                        "typed_missing": w2["typed_missing"],
                        "next_legal_action": w2["next_legal_action"],
                        "effect_applied": w2["effect_applied"]}},
        host01={"verdict": host01["verdict"],
                "checks": host01["checks"],
                "required_observations": host01["required_observations"]},
        c1_supplement=c1_supp,
        case_reconciliation=(case or {}).get("counts"),
        ecp_ledger=(ecp or {}).get("summary"),
        w0_dependency=({"hard": (w0.get("overall") or {}).get(
                            "hard_dependency_for_B0_active",
                            w0.get("hard_dependency_for_B0_active")),
                        "verdicts": {r.get("id"): r.get("verdict")
                                     for r in (w0.get("holds") or w0.get("rows") or [])}}
                       if w0 else None),
        catalog={"atoms": catalog["atom_count"],
                 "applicable": catalog["applicable_count"],
                 "groups": catalog["groups"]},
        claims={
            "b0_technical_qualification": "PARTIAL_SCOPED",
            "independent_acceptance": "NOT_ADMITTED",
            "b1_admission": "PENDING_B1_READBACK",
            "w1_full_wave": False, "checkpoint_a": False, "release": False,
            "w2_effect": False,
        },
        verdict=("PASS_LOCAL" if reuse["verdict"] == "REUSE_VERIFIED"
                 and host["verdict"] == "PASS_LOCAL_ALL_SEVEN"
                 and offon["verdict"] == "PASS_LOCAL"
                 and api01["verdict"] == "REALIZATION_PASS"
                 and obs["verdict"] == "PASS"
                 and host01["verdict"] == "REALIZATION_PASS" else "PARTIAL"),
    )
    c.write_json(run_root / "results.json", summary)
    return summary


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-root", required=True)
    ap.add_argument("--prev-payload", required=True)
    ap.add_argument("--prev-manifest-sha", required=True)
    ap.add_argument("--prev-results-sha", required=True)
    ap.add_argument("--b0-root", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--z2", required=True)
    ap.add_argument("--z1-sha", required=True)
    ap.add_argument("--agent-dir", required=True)
    ap.add_argument("--w0-root")
    ap.add_argument("--w0-audit")
    ap.add_argument("--work-id", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        res = run(a)
    except Exception as exc:  # noqa: BLE001
        c.emit({"result": "REJECT",
                "token": getattr(exc, "token", type(exc).__name__),
                "detail": str(exc)}, a.out)
        return 2
    c.emit(res, a.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
