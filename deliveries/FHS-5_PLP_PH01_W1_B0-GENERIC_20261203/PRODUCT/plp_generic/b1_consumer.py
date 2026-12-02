"""Fresh consumer for a B1 admission receipt and RVI."""
from __future__ import annotations

import argparse
import json
import os
import socket
import time
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="plp-b1-consumer")
    ap.add_argument("--receipt", required=True)
    ap.add_argument("--rvi", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--consumer-id", required=True)
    args = ap.parse_args(argv)
    receipt = json.loads(Path(args.receipt).read_text(encoding="utf-8"))
    rvi = json.loads(Path(args.rvi).read_text(encoding="utf-8"))
    result = receipt.get("result", {})
    checks = {
        "receipt_ok": bool(result.get("ok")),
        "expected_observed": result.get("expected") == result.get("observed"),
        "effect_false": receipt.get("effect_applied") is False,
        "op_in_b1_min": receipt.get("case_id") in rvi.get("B1_min", []),
        "rvi_has_formula": "B1_min" in rvi,
    }
    out = {
        "ok": all(checks.values()),
        "schema": "FHS5.PLP.B1.ConsumerReceipt@1",
        "consumer_id": args.consumer_id,
        "pid": os.getpid(),
        "host": socket.gethostname(),
        "readback_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "checks": checks,
        "used_fields": ["case_id", "result.expected", "result.observed", "effect_applied",
                        "B1_min"],
        "effect_applied": False,
    }
    p = Path(args.out).resolve()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    return 0 if out["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
