#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Per-ECP binding review for the 63 B1 ECP atoms.

This does not pretend that a generic case runner proves each ECP. It binds
each ID to its actual W1 closure-matrix status and source line, and separates
executable-bound, author-local review-bound, and original-domain holds.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


EXECUTABLE_IDS = {
    # Real runtime cases that directly exercise these ECP predicates.
    "DEV-OP-06", "OPS-OP-06", "OPS-POST-03", "DEV-PERM-01",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--b1", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--matrix", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    b1 = Path(args.b1)
    z1 = Path(args.z1)
    atoms = json.loads((b1 / "assets" / "B1_FINAL_REMAINING.json").read_text(
        encoding="utf-8"))["atoms"]
    ecp = [a for a in atoms if a.get("group") == "B1-W1-ECP"
           and a["id"] not in ("W1-ECP:OPS-CON-01", "W1-ECP:OPS-CON-03")]
    matrix = json.loads(Path(args.matrix).read_text(encoding="utf-8"))
    rows = {r["id"]: r for r in matrix["ecp"]["rows"]}
    texts = {}
    for name in ("01_W1_DEV_ECP.md", "02_W1_OPS_ECP.md"):
        texts[name] = (z1 / name).read_text(encoding="utf-8-sig").splitlines()

    out_rows = []
    counts = {"EXECUTABLE_BOUND": 0, "REVIEW_BOUND_AUTHOR_LOCAL": 0,
              "HOLD_ORIGINAL_DOMAIN": 0, "HOLD_NAMED": 0}
    for a in ecp:
        pid = a["predicate"]
        m = rows.get(pid, {})
        status = m.get("author_status", "UNKNOWN")
        domain = m.get("original_domain", "UNKNOWN")
        source = None
        line = None
        for name, lines in texts.items():
            for i, text in enumerate(lines, 1):
                if f"`{pid}`" in text:
                    source, line = name, i
                    break
            if source:
                break
        if pid in EXECUTABLE_IDS and status.startswith("CLOSED"):
            binding = "EXECUTABLE_BOUND"
            entry = "B0/impl/b0_case_runner.py"
        elif status == "CLOSED_AUTHOR_LOCAL":
            binding = "REVIEW_BOUND_AUTHOR_LOCAL"
            entry = "W1/evidence/10_W1_ECP_TQAEP_CLOSURE_MATRIX.json#" + pid
        elif status == "CLOSED_WITH_NAMED_HOLD":
            binding = "HOLD_NAMED"
            entry = "PENDING_NAMED_HOLD"
        else:
            binding = "HOLD_ORIGINAL_DOMAIN"
            entry = "PENDING_ORIGINAL_DOMAIN_ENTRY"
        counts[binding] = counts.get(binding, 0) + 1
        out_rows.append({
            "id": a["id"],
            "predicate": pid,
            "source": source,
            "line": line,
            "author_status": status,
            "original_domain": domain,
            "binding": binding,
            "entry": entry,
            "admitted_executable": binding == "EXECUTABLE_BOUND",
        })
    out = {
        "schema": "FHS5.PLP.B1.EcpBinding@1",
        "note": "Per-ID binding; no generic runner is claimed to prove every ECP.",
        "total": len(out_rows),
        "counts": counts,
        "rows": out_rows,
    }
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8")
    print(json.dumps({"total": len(out_rows), "counts": counts}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
