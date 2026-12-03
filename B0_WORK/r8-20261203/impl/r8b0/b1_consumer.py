"""Fresh B1 consumer: verify the B1 3+2 pack and recompute RVI."""
from __future__ import annotations

import argparse
import json
import os
import socket
import time
from pathlib import Path

from .orig import sha256_file
from .strict import canonical_sha


def _j(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def consume(pack: Path, adoption: Path, rvi: Path, out: Path,
            admission: Path | None = None, b0_root: Path | None = None) -> dict:
    man = _j(pack / "04_SOURCE_MANIFEST.json")
    ad = _j(adoption)
    r = _j(rvi)
    checks = {}
    checks["adoption_pin"] = ad.get("pack_04_sha256") == sha256_file(
        pack / "04_SOURCE_MANIFEST.json")
    checks["pack_files"] = all(
        (pack / f["path"]).is_file() and sha256_file(pack / f["path"]) == f["sha256"]
        for f in man["pack_files"]
    )
    R, Vx, Vb, I = (set(r[k]) for k in ("R_required", "V_existing", "V_B0", "I"))
    checks["subset"] = Vx <= R and Vb <= R and I <= R
    checks["unique_keys"] = len(r["keyset"]) == len(set(r["keyset"]))
    recomputed = (R - Vx - Vb) | I
    checks["formula"] = sorted(recomputed) == sorted(r["B1_min"])
    checks["no_dup_credit"] = not (Vx & Vb)
    if b0_root:
        acc = _j(b0_root / "acceptance.json")
        checks["b0_accepted"] = acc.get("accepted") is True and acc.get("status") == "SCOPED_B0_QUALIFIED"
        checks["b0_sha"] = acc.get("candidate_sha256") == man["b0"]["candidate_sha256"]
        checks["b0_files"] = (
            sha256_file(b0_root / "acceptance.json") == man["b0"]["acceptance_sha256"]
            and sha256_file(b0_root / "CH.json") == man["b0"]["ch_sha256"]
        )
    adm_check = None
    if admission:
        a = _j(admission)
        exp = a.get("expected") or {}
        obs = a.get("observed") or {}
        exp_obs = True
        for k, v in exp.items():
            if v == "non-empty":
                exp_obs = exp_obs and bool(obs.get(k))
            else:
                exp_obs = exp_obs and obs.get(k) == v
        adm_check = {
            "admitted": a.get("admitted") is True,
            "operation_id": a.get("operation_id") == "W1-O1",
            "case_id": a.get("case_id") == "W1-HOST-01",
            "in_b1_min": a.get("case_id") in set(r["B1_min"]),
            "effect_false": a.get("effect_applied") is False,
            "seven_keys": all(a.get("seven_keys", {}).get(k) for k in (
                "project_id", "subject_id", "scope", "profile", "wave",
                "operation_id", "case_id")),
            "expected_observed": exp_obs,
            "raw_present": bool(a.get("raw")),
        }
        checks["admission"] = all(adm_check.values())
    result = {
        "ok": all(checks.values()),
        "schema": "FHS5.PLP.B1.FreshConsumer@1",
        "consumer_id": f"b1-fresh-{socket.gethostname()}-{os.getpid()}",
        "pid": os.getpid(),
        "host": socket.gethostname(),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "action": "verify_b1_pack",
        "used_fields": ["R_required", "V_existing", "V_B0", "I", "B1_min",
                        "B0 candidacy", "first admission"],
        "checks": checks,
        "admission_checks": adm_check,
        "counts": r["counts"],
        "b1_min_count": len(r["B1_min"]),
        "rvi_digest": canonical_sha(r),
        "scope_echo": man.get("scope"),
        "effect_applied": False,
        "readback": True,
        "consumed": True,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="r8b0.b1_consumer")
    ap.add_argument("--pack", required=True)
    ap.add_argument("--adoption", required=True)
    ap.add_argument("--rvi", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--admission")
    ap.add_argument("--b0-root")
    args = ap.parse_args(argv)
    result = consume(
        Path(args.pack), Path(args.adoption), Path(args.rvi), Path(args.out),
        Path(args.admission) if args.admission else None,
        Path(args.b0_root) if args.b0_root else None,
    )
    print(json.dumps({"ok": result["ok"], "checks": result["checks"]}))
    return 0 if result["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
