"""Fresh W2 minimal consumer of the W1 scoped-closeout handoff."""
from __future__ import annotations

import argparse
import json
import os
import socket
import time
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="plp-w2-min")
    ap.add_argument("--delivery", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    d = Path(args.delivery).resolve()
    rvi = json.loads((d / "W1" / "RVI_FULL.json").read_text(encoding="utf-8"))
    acc = json.loads((d / "B0" / "acceptance.json").read_text(encoding="utf-8"))
    cand = json.loads((d / "B0" / "candidate.json").read_text(encoding="utf-8"))
    b1 = json.loads((d / "B1" / "RVI.json").read_text(encoding="utf-8"))
    admission = json.loads((d / "B1" / "admission.json").read_text(encoding="utf-8"))
    contract = d / "W1" / "W1-MP" / "00_ORSP.md"
    ok = contract.is_file() and acc.get("status") == "SCOPED_B0_QUALIFIED_NOT_ACCEPTED_FINAL"
    out = {
        "ok": ok,
        "schema": "FHS5.PLP.W2.MinimalConsumer@1",
        "consumer_id": "w2-minimal-fresh-consumer",
        "pid": os.getpid(),
        "host": socket.gethostname(),
        "readback_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "selected_contract": "W1/W1-MP/00_ORSP.md",
        "used_fields": ["b0_candidate", "b0_status", "b1_full_min", "w1_contract"],
        "b0_candidate": cand.get("candidate_id"),
        "b0_status": acc.get("status"),
        "b1_full_min": rvi.get("B1_min_count"),
        "b1_first_admission": admission.get("operation_id"),
        "w2_admission": "NOT_ADMITTED_W1_NOT_FULL",
        "typed_next": "close W1 BUILD_FIRST/external/protected rows before W2 admission",
        "effect_applied": False,
        "protected_effect": False,
        "readback": True,
    }
    p = Path(args.out).resolve()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    print(json.dumps({"ok": ok, "w2_admission": out["w2_admission"],
                      "b1_full_min": out["b1_full_min"]}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
