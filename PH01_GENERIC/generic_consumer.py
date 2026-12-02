#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fresh Consumer for the Generic E2E output."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import generic_product as gp


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    ap.add_argument("--expect-digest", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    try:
        verified = gp.verify(Path(args.output), args.expect_digest)
    except gp.ProductError as exc:
        print(json.dumps({"verdict": "FAIL", "token": exc.token}, ensure_ascii=False))
        return 2
    receipt = {
        "schema": "FHS5.GENERIC.ConsumerReceipt@1",
        "consumer_kind": "fresh_process",
        "action": "read_and_use_sum",
        "used_fields": verified["used_fields"],
        "case_id": verified["case_id"],
        "sum": verified["sum"],
        "digest": verified["digest"],
        "effect_applied": verified["effect_applied"],
        "verified": True,
    }
    Path(args.out).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8")
    print(json.dumps({"verdict": "PASS", "sum": verified["sum"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
