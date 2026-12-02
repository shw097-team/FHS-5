#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generic Native E2E orchestrator: POS, NEG, SEC/EDGE, recovery."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

import generic_product as gp


def call(args: list[str]) -> tuple[int, dict]:
    cp = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True,
                        encoding="utf-8")
    line = cp.stdout.strip().splitlines()[-1] if cp.stdout.strip() else ""
    try:
        return cp.returncode, json.loads(line)
    except Exception:
        return cp.returncode, {"raw": cp.stdout[-500:], "stderr": cp.stderr[-500:]}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    root = Path(args.root)
    out = Path(args.out)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    contract = root / "contract.json"
    run_dir = out / "run"
    req = out / "request.json"
    req.write_text(json.dumps({
        "case_id": "GENERIC-001",
        "subject": "FHS-5_GENERIC/E2E",
        "scope": "GENERIC",
        "effect": "COMPUTE",
        "payload": {"a": 2, "b": 3},
    }, ensure_ascii=False), encoding="utf-8")
    results = []

    rc, run = call([str(root / "generic_product.py"), "run", "--request", str(req),
                    "--out-dir", str(run_dir), "--contract", str(contract)])
    results.append({"name": "pos_run", "ok": rc == 0 and run.get("verdict") == "PASS",
                    "detail": run})
    output = run_dir / "output.json"
    rc, ver = call([str(root / "generic_product.py"), "verify", "--output", str(output),
                    "--expect-digest", str(run.get("digest"))])
    results.append({"name": "pos_verify", "ok": rc == 0 and ver.get("verdict") == "PASS",
                    "detail": ver})
    rc, con = call([str(root / "generic_consumer.py"), "--output", str(output),
                    "--expect-digest", str(run.get("digest")),
                    "--out", str(out / "consumer_receipt.json")])
    results.append({"name": "pos_consumer", "ok": rc == 0 and con.get("verdict") == "PASS",
                    "detail": con})

    def neg(name, mutation, token):
        p = out / f"{name}.json"
        p.write_text(json.dumps(mutation, ensure_ascii=False), encoding="utf-8")
        rc, res = call([str(root / "generic_product.py"), "run", "--request", str(p),
                        "--out-dir", str(out / f"{name}_run"), "--contract", str(contract)])
        results.append({"name": name, "ok": rc != 0 and res.get("token") == token,
                        "detail": res})

    base = json.loads(req.read_text(encoding="utf-8"))
    neg("extra_field", {**base, "extra": 1}, "SCHEMA_REJECT")
    missing = dict(base); missing.pop("payload")
    neg("missing_field", missing, "SCHEMA_REJECT")
    neg("wrong_scope", {**base, "scope": "FHS"}, "SCOPE_MISMATCH")
    neg("forbidden_effect", {**base, "effect": "WRITE"}, "FORBIDDEN_EFFECT")

    try:
        gp.inside(run_dir, "../escape")
        path_ok = False
        path_detail = "accepted"
    except gp.ProductError as exc:
        path_ok = exc.token == "PATH_OUTSIDE_ROOT"
        path_detail = exc.token
    results.append({"name": "path_escape", "ok": path_ok, "detail": path_detail})

    rc, stale = call([str(root / "generic_product.py"), "verify", "--output", str(output),
                      "--expect-digest", "0" * 64])
    results.append({"name": "stale_digest", "ok": rc != 0 and stale.get("token") == "DIGEST_MISMATCH",
                    "detail": stale})

    output.unlink()
    rc, rerun = call([str(root / "generic_product.py"), "run", "--request", str(req),
                      "--out-dir", str(run_dir), "--contract", str(contract)])
    rc2, rever = call([str(root / "generic_product.py"), "verify", "--output", str(output),
                       "--expect-digest", str(rerun.get("digest"))])
    results.append({"name": "recovery", "ok": rc == 0 and rc2 == 0 and rever.get("verdict") == "PASS",
                    "detail": rever})

    ok = all(r["ok"] for r in results)
    receipt = {
        "schema": "FHS5.GENERIC.E2E@1",
        "generated_at": "2026-12-02",
        "root": str(root),
        "results": results,
        "failed": [r["name"] for r in results if not r["ok"]],
        "verdict": "PASS" if ok else "FAIL",
    }
    (out / "GENERIC_E2E.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": receipt["verdict"],
                      "failed": receipt["failed"], "count": len(results)},
                     ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
