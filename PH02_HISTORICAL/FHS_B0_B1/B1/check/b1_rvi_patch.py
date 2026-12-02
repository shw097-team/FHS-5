#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Correct RVI entries to real B1 entries without changing R/V/I."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


CASE_ENTRY = {
    "W1-CASE:W1-API-01": "B0/impl/b0_g3_bridge.py",
    "W1-CASE:W1-R3-01": "B0/impl/b0_g3_consumer.py",
    "W1-CASE:W1-HOST-01": "B0/check/b0_served_consumer.py",
    "W1-CASE:W1-R3-02": "B1/check/b1_probes.py",
    "W1-CASE:W1-R3-04": "B1/check/b1_probes.py",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rvi", required=True)
    ap.add_argument("--binding", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    rvi = json.loads(Path(args.rvi).read_text(encoding="utf-8"))
    binding = json.loads(Path(args.binding).read_text(encoding="utf-8"))
    bmap = {r["id"]: r for r in binding["rows"]}
    changed = 0
    for row in rvi["rows"]:
        rid = row["id"]
        if row.get("group") == "B1-W1-ECP" and rid in bmap:
            row["entry"] = bmap[rid]["entry"]
            row["ecp_binding"] = bmap[rid]["binding"]
            row["admitted_executable"] = bmap[rid]["admitted_executable"]
            changed += 1
        elif rid in CASE_ENTRY:
            row["entry"] = CASE_ENTRY[rid]
            changed += 1
        elif row.get("group") == "B1-W1-SOD":
            row["entry"] = "b0_checker + b0_consumer"
            changed += 1
        elif row.get("group") == "B1-W2-READ":
            row["entry"] = "B0/impl/b0_case_consumer.py w2-read"
            changed += 1
        elif row.get("group") in ("B1-W1-ACC", "B1-W1-FUO", "B1-W1-WP"):
            row["entry"] = "B1 acceptance review"
            changed += 1
    rvi["entry_correction"] = {
        "changed_rows": changed,
        "basis": "B1/check/b1_ecp_review.py + real B0/B1 entries",
        "run_cases_nf_on_at2": "SCHEMA_UNSUPPORTED; not used",
        "rvi_unchanged": True,
    }
    Path(args.out).write_text(json.dumps(rvi, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8")
    print(json.dumps({"changed_rows": changed, "b1_min": rvi["b1_min"],
                      "counts": rvi["dispositions"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
