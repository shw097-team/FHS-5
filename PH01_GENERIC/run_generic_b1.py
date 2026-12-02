#!/usr/bin/env python3
"""Run the remaining Generic B1 operation GENERIC-002."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def call(args):
    cp = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True,
                        encoding="utf-8")
    line = cp.stdout.strip().splitlines()[-1] if cp.stdout.strip() else ""
    return cp.returncode, json.loads(line)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    root = Path(args.root)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rc, run = call([str(root / "generic_product.py"), "run",
                    "--request", str(root / "request_002.json"),
                    "--out-dir", str(out), "--contract", str(root / "contract_002.json")])
    digest = run.get("digest")
    rc2, ver = call([str(root / "generic_product.py"), "verify",
                     "--output", str(out / "output.json"),
                     "--expect-digest", str(digest)])
    rc3, con = call([str(root / "generic_consumer.py"),
                     "--output", str(out / "output.json"),
                     "--expect-digest", str(digest),
                     "--out", str(out / "consumer_receipt.json")])
    ok = rc == 0 and rc2 == 0 and rc3 == 0 and run.get("verdict") == "PASS"
    admission = {
        "schema": "FHS5.GENERIC.B1Admission@1",
        "op": "GENERIC-002",
        "entry": "PH01_GENERIC/generic_product.py run + verify + generic_consumer.py",
        "expected": "case GENERIC-002, scope GENERIC, sum=30, digest, effect_applied=false",
        "authority": "Owner Generic-only adoption; non-protected COMPUTE",
        "preflight": "contract_002 + request_002 exact; path confinement",
        "write_set": str(out),
        "recovery": "delete output and rerun",
        "evidence": {
            "run": run,
            "verify": ver,
            "consumer": con,
            "consumer_receipt": str(out / "consumer_receipt.json"),
        },
        "verdict": "ADMITTED_AND_EVIDENCED" if ok else "FAIL",
    }
    (out / "B1_GENERIC_ADMISSION.json").write_text(
        json.dumps(admission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": admission["verdict"], "sum": run.get("sum")},
                     ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
