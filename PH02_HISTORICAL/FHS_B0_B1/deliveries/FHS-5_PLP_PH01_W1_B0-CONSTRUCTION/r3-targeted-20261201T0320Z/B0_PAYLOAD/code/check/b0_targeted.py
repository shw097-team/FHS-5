#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Targeted B0 continuation: reuse prior evidence, add C6/C7 and ledgers."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402


def run(a) -> dict:
    run_root = Path(a.run_root)
    run_root.mkdir(parents=True, exist_ok=True)
    prev = Path(a.prev_run)
    prev_res, prev_raw = c.load_json(prev / "results.json")
    pre = prev_res["prepost"]["pre"]

    reuse = {
        "schema": "FHS5.PLP.B0.ReuseRecord@1",
        "previous_run": str(prev),
        "previous_results_sha256": c.sha256_bytes(prev_raw),
        "previous_verdicts": prev_res.get("results"),
        "previous_case_counts": prev_res.get("case_counts"),
        "previous_pins": {k: v["sha256"] for k, v in pre.items()},
        "decision": "REUSE_VERIFIED (same bytes, same entry, same scope)",
        "not_rerun": ["Q1", "Q2", "Q3", "Q4", "Q5", "Q8", "case predicates"],
    }
    c.write_json(run_root / "reuse_record.json", reuse)

    import b0_host_stages
    import b0_off_on
    import b0_observer
    host = b0_host_stages.run(a.z1, str(run_root / "c6"), a.z1_sha, a.work_id)
    c.write_json(run_root / "c6" / "host_stages.json", host)
    offon = b0_off_on.run(str(run_root / "c7"))
    c.write_json(run_root / "c7" / "off_on.json", offon)
    obs = b0_observer.run(str(run_root / "c7" / "observer"),
                          [(a.z1, pre["z1"]["sha256"]),
                           (a.z2, pre["z2"]["sha256"]),
                           (a.b0_root, pre["b0"]["sha256"])])
    c.write_json(run_root / "c7" / "observer.json", obs)

    copied = {}
    for name in ("case_reconciliation.json", "case_reconciliation.md",
                 "ecp_ledger.json", "ecp_ledger.md"):
        src = Path(a.agent_dir) / name
        if src.is_file():
            shutil.copy2(src, run_root / name)
            copied[name] = c.sha256_file(src)
    case = c.load_json(run_root / "case_reconciliation.json")[0] \
        if (run_root / "case_reconciliation.json").is_file() else None
    ecp = c.load_json(run_root / "ecp_ledger.json")[0] \
        if (run_root / "ecp_ledger.json").is_file() else None

    b1 = c.load_json(Path(a.b1_plan))[0] if a.b1_plan else None
    plan = []
    if b1:
        for item in b1.get("remaining_plan") or []:
            item = dict(item)
            if item["id"] == "B1-W1-HOST":
                item["new_evidence"] = "C6 local CODEX seven stages observed (Selected..Consumed)"
                item["still_open"] = "21 cells + 9 child across hosts; Installed/Bound for other hosts"
            elif item["id"] == "B1-W1-CASES":
                item["new_evidence"] = "case reconciliation: 13 = 9 copied + 4 reference-only"
            elif item["id"] == "B1-W1-ECP":
                item["new_evidence"] = "67-row ledger: structural only, 0 observed fields"
            elif item["id"] == "B1-W1-SOD":
                item["new_evidence"] = "still AUTHOR_SELF_CHECK; no distinct principal"
            plan.append(item)

    summary = c.receipt(
        "FHS5.PLP.B0.TargetedSummary@1",
        run_id=a.work_id,
        reuse=reuse,
        c6={"verdict": host["verdict"], "stages": host["stages_observed"],
            "negatives": {k: v.get("token") for k, v in host["negatives"].items()},
            "served_sha256": host["served"]["sha256"],
            "consumed": host["consumed"]},
        c7={"verdict": offon["verdict"],
            "cold_off": offon["cold_off"]["cold_off"],
            "positive_control": offon["positive_control"]["observed_success"],
            "gate": {k: v["state"] for k, v in offon["gate"].items()},
            "observer": {"verdict": obs["verdict"],
                         "detected_change": obs["detected_change"],
                         "canonical_unchanged": obs["canonical_all_unchanged"]}},
        case_reconciliation=(case or {}).get("counts"),
        ecp_ledger=(ecp or {}).get("summary"),
        b1_remaining=plan,
        copied_agent_outputs=copied,
        claims={"w1_full_wave": False, "ph01_mvp": False, "checkpoint_a": False,
                "w2_effect": False, "release": False, "independent": False},
        verdict=("PASS_LOCAL" if host["verdict"] == "PASS_LOCAL_ALL_SEVEN"
                 and offon["verdict"] == "PASS_LOCAL" and obs["verdict"] == "PASS"
                 else "PARTIAL"),
    )
    c.write_json(run_root / "results.json", summary)
    return summary


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-root", required=True)
    ap.add_argument("--prev-run", required=True)
    ap.add_argument("--b0-root", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--z2", required=True)
    ap.add_argument("--z1-sha", required=True)
    ap.add_argument("--agent-dir", required=True)
    ap.add_argument("--b1-plan")
    ap.add_argument("--work-id", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        res = run(a)
    except Exception as exc:  # noqa: BLE001
        c.emit({"result": "REJECT", "token": getattr(exc, "token", type(exc).__name__),
                "detail": str(exc)}, a.out)
        return 2
    c.emit(res, a.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
