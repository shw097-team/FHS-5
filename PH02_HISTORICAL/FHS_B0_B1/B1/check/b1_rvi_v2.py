#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B1 RVI v2: add the 7 omitted GPT_WORK PH02 stages, outside-R N/A, and
rename the misleading 'admitted_executable' label to 'binding_executable'."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


GPT_WORK = [
    "HOST:GPT_WORK:Selected", "HOST:GPT_WORK:Loaded", "HOST:GPT_WORK:Installed",
    "HOST:GPT_WORK:Bound", "HOST:GPT_WORK:Invoked",
    "HOST:GPT_WORK:ActualServed", "HOST:GPT_WORK:Consumed",
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rvi", required=True)
    ap.add_argument("--ecp", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    rvi = json.loads(Path(args.rvi).read_text(encoding="utf-8"))
    ecp = json.loads(Path(args.ecp).read_text(encoding="utf-8"))

    existing = {r["id"] for r in rvi["rows"]}
    for rid in GPT_WORK:
        if rid in existing:
            continue
        rvi["rows"].append({
            "id": rid,
            "group": "B1-W1-HOST",
            "phase": "B1_NOW",
            "predicate": rid.split(":", 2)[2],
            "owner": "Host Owner",
            "entry": "PENDING_PH02",
            "disposition": "PH02_DEFER",
            "v_existing": False,
            "v_b0": False,
            "reason": "r6 catalog omitted the GPT_WORK 7 stages; original other-host 21 = ChatGPT7+GPT_WORK7+Hermes7",
        })

    for r in rvi["rows"]:
        if "admitted_executable" in r:
            r["binding_executable"] = r.pop("admitted_executable")
            r["admission_state"] = "NOT_ADMITTED"
    rvi["dispositions"]["PH02_DEFER"] = sum(
        1 for r in rvi["rows"] if r.get("disposition") == "PH02_DEFER")
    rvi["candidate_rows"] = 131
    rvi["candidate_complete_rows"] = len(rvi["rows"])
    rvi["ph02"]["count"] = rvi["dispositions"]["PH02_DEFER"]
    rvi["ph02"]["ids"] = [r["id"] for r in rvi["rows"]
                          if r.get("disposition") == "PH02_DEFER"]
    rvi["outside_r_na"] = [
        {"id": "W1-ECP:OPS-POST-04", "state": "PH02_NON_APPLICABLE",
         "reason": "PH-D01 Hermes 3 child rows; PH02 is not N/A and not PASS"},
        {"id": "W1-ECP:OPS-RB-01", "state": "OUTSIDE_R_NA",
         "reason": "container probe is not the Native CODEX entry",
         "owner": "W1 Case Owner",
         "resume": "only if a container-probe scope is adopted"},
    ]
    rvi["host_denominator"] = {
        "original_other_host_cells": 21,
        "original_child": 9,
        "candidate_other_host_cells": 14,
        "missing_from_candidate": 7,
        "missing_ids": GPT_WORK,
        "note": "The 7 are PH02; B1_min is unchanged.",
    }
    rvi["phase"] = {"B1_NOW": rvi["b1_min"], "B1_LATER": 0,
                    "candidate_phase": {"B1_NOW": 114, "B1_LATER": 17},
                    "note": "live phase excludes PH02 and other-wave"}
    rvi["ecp_binding"] = {"total": ecp["total"], "counts": ecp["counts"],
                          "note": "binding_executable is not admission"}
    rvi["conservation"] = {
        "candidate_complete": rvi["candidate_complete_rows"],
        "b1_keep": rvi["dispositions"]["KEEP"],
        "v_existing": rvi["v_existing"]["count"],
        "ph02": rvi["dispositions"]["PH02_DEFER"],
        "other_wave": rvi["dispositions"]["OTHER_WAVE"],
        "equation": "138 = 83 + 3 + 35 + 17",
        "r": "101 = 86 + 15",
        "applicable": "100 = 86 + 14",
        "b1_min": "83 = 100 - 14 - 3",
    }
    Path(args.out).write_text(json.dumps(rvi, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8")
    print(json.dumps({"candidate_complete": rvi["candidate_complete_rows"],
                      "dispositions": rvi["dispositions"],
                      "b1_min": rvi["b1_min"],
                      "outside_r_na": len(rvi["outside_r_na"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
