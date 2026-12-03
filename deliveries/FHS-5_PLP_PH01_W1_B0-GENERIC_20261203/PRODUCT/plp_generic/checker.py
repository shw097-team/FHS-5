"""Independent checker process for the W1_B0/B1 delivery."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import socket
import time
from pathlib import Path


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="plp-checker")
    ap.add_argument("--delivery", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    d = Path(args.delivery).resolve()
    failures = []
    checks = {}

    summary = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    for step, value in summary.get("steps", {}).items():
        checks[f"summary.{step}"] = bool(value.get("ok"))
        if not value.get("ok"):
            failures.append(f"summary.{step} not ok")

    cand = json.loads((d / "B0" / "candidate.json").read_text(encoding="utf-8"))
    ev = d / "EVIDENCE" / "run-final"
    for row in cand.get("files", []):
        p = ev / row["path"]
        ok = p.is_file() and p.stat().st_size == row["bytes"] and sha(p) == row["sha256"]
        checks[f"candidate.{row['path']}"] = ok
        if not ok:
            failures.append(f"candidate hash: {row['path']}")
    checks["candidate.no_self_or_b1"] = not any(
        r["path"].startswith(("b0/", "b1/")) or r["path"] in ("summary.json", "CLOSEOUT.md", "HANDOFF.md")
        for r in cand.get("files", [])
    )
    if not checks["candidate.no_self_or_b1"]:
        failures.append("candidate contains post-acceptance/self paths")

    acc = json.loads((d / "B0" / "acceptance.json").read_text(encoding="utf-8"))
    for key, value in acc.get("checks", {}).items():
        checks[f"acceptance.{key}"] = bool(value)
        if not value:
            failures.append(f"acceptance.{key} not true")

    rvi = json.loads((d / "B1" / "RVI.json").read_text(encoding="utf-8"))
    r = set(rvi.get("R_required", []))
    v = set(rvi.get("V_B0", []))
    i = set(rvi.get("I", []))
    b1 = set(rvi.get("B1_min", []))
    calc = (r - v) | i
    checks["rvi.formula"] = calc == b1
    checks["rvi.v_subset"] = v.issubset(r)
    if not checks["rvi.formula"]:
        failures.append("B1_min does not equal (R-V) union I")
    if not checks["rvi.v_subset"]:
        failures.append("V_B0 is not a subset of R_required")

    adm = json.loads((d / "B1" / "admission.json").read_text(encoding="utf-8"))
    checks["admission.in_b1_min"] = adm.get("operation_id") in b1
    checks["admission.expected_observed"] = adm.get("expected") == adm.get("observed")
    checks["admission.effect_false"] = adm.get("effect_applied") is False
    for key in ("admission.in_b1_min", "admission.expected_observed", "admission.effect_false"):
        if not checks[key]:
            failures.append(key)

    con = json.loads((d / "B1" / "consumer.json").read_text(encoding="utf-8"))
    checks["b1.consumer_ok"] = bool(con.get("ok"))
    if not checks["b1.consumer_ok"]:
        failures.append("B1 consumer not ok")

    scratch_hits = []
    for p in d.rglob("*"):
        if p.is_file() and p.suffix.lower() in {".json", ".md", ".py", ".txt"}:
            rel = str(p.relative_to(d)).replace("\\", "/")
            if rel in ("PRODUCT/plp_generic/checker.py", "PRODUCT/plp_generic/accept.py"):
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if "Documents\\Codex" in text or "Documents/Codex" in text:
                scratch_hits.append(str(p.relative_to(d)))
    checks["no_scratch_paths"] = not scratch_hits
    if scratch_hits:
        failures.append("scratch paths: " + ",".join(scratch_hits[:3]))

    out = {
        "ok": not failures,
        "schema": "FHS5.PLP.B0.Checker@1",
        "checker_id": "b0-independent-checker",
        "pid": os.getpid(),
        "host": socket.gethostname(),
        "checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "delivery": str(d),
        "candidate": cand.get("candidate_id"),
        "candidate_files": cand.get("file_count"),
        "candidate_aggregate": cand.get("aggregate_sha256"),
        "checks": checks,
        "check_count": len(checks),
        "failures": failures,
        "effect_applied": False,
    }
    p = Path(args.out).resolve()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    print(json.dumps({"ok": out["ok"], "checks": len(checks), "failures": failures[:5]}))
    return 0 if out["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
