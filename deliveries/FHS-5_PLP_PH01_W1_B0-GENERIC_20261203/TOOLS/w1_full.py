"""Build the W1 full-wave R/V/I inventory, 67-row matrix and W1-MP 3+2 files.

This is a scoped-closure artifact: it records exactly what is locally closed,
what still needs construction, and which items are blocked by external Host or
protected-effect authority.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\b0-r2-20261201").resolve()
DEL = W / r"deliveries\FHS-5_PLP_PH01_W1_B0-GENERIC_20261203"
OUT = W / r"B0_WORK\w1-generic-20261203\out-final"
CLOSURE = W / r"PH02_HISTORICAL\FHS_B0_B1\W1\evidence\10_W1_ECP_TQAEP_CLOSURE_MATRIX.json"
Z1_MANIFEST = W.parents[1] / r"FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY\FHS-5_PLP_W1_NATIVE_FIRST\05_W1_SOURCE_MANIFEST.json"


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def jwrite(p: Path, obj) -> None:
    write(p, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


PASS_LOCAL = {
    "DEV-APP-01", "DEV-EFF-01", "DEV-PRE-01", "DEV-PRE-02", "DEV-PRE-05",
    "DEV-WS-01", "DEV-WS-02", "DEV-WS-03", "DEV-WS-04",
    "DEV-PROH-01", "DEV-PROH-02", "DEV-PROH-03", "DEV-PROH-04",
    "DEV-OP-01", "DEV-OP-02", "DEV-OP-04", "DEV-OP-06",
    "DEV-ADP-01", "DEV-ADP-02", "DEV-ADP-04",
    "DEV-POST-01", "DEV-POST-02", "DEV-POST-03", "DEV-POST-05",
    "DEV-RB-01", "DEV-RB-02", "DEV-RB-03",
    "DEV-IDEM-01", "DEV-IDEM-03", "DEV-PERM-01",
    "OPS-APP-01", "OPS-PRE-01", "OPS-PRE-02", "OPS-PRE-04",
    "OPS-CON-02", "OPS-OP-04", "OPS-OP-05", "OPS-OP-06",
    "OPS-POST-02", "OPS-POST-05", "OPS-RB-01", "OPS-RB-02",
    "OPS-REC-01", "OPS-REC-02", "OPS-REC-03",
    "OPS-STOP-01", "OPS-RESUME-01",
}

EXTERNAL = {
    "OPS-CON-01", "OPS-CON-03", "OPS-POST-01", "OPS-POST-04",
}

PROTECTED = {
    "OPS-EFF-01", "OPS-OP-01", "OPS-OP-02", "OPS-OP-03", "OPS-REC-04",
}


def classify(row: dict) -> dict:
    rid = row["id"]
    base = {"id": rid, "requirement": row.get("requirement", ""),
            "source": "PH02_HISTORICAL/.../10_W1_ECP_TQAEP_CLOSURE_MATRIX.json"}
    if rid in PASS_LOCAL:
        return {**base, "status": "B0_LOCAL_MAP", "owner": "W1 B1",
                "evidence": "B0 EVIDENCE/run-final + W1 matrix",
                "resume": "mapped to a B0 receipt, but not subtracted from B1_min"}
    if rid in EXTERNAL:
        return {**base, "status": "NOT_ADMITTED_EXTERNAL_HOST", "owner": "Host/SoD owner",
                "evidence": "no real ChatGPT/Hermes served receipt",
                "resume": "real external Host + distinct principal"}
    if rid in PROTECTED:
        return {**base, "status": "NOT_ADMITTED_PROTECTED_EFFECT", "owner": "W2/Issuer",
                "evidence": "no ISSUED protected-effect grant",
                "resume": "W2 exact ISSUED grant; not in W1"}
    return {**base, "status": "BUILD_FIRST", "owner": "W1 B1",
            "evidence": "real recipe required; no fabricated Oracle",
            "resume": "implement per original ECP with a real entry and expected"}


def main() -> int:
    closure = json.loads(CLOSURE.read_text(encoding="utf-8"))
    ecp_rows = closure["ecp"]["rows"]
    z1 = json.loads(Z1_MANIFEST.read_text(encoding="utf-8"))
    cases = [c["case_id"] for c in z1.get("cases", [])]
    r_required = [r["id"] for r in ecp_rows] + cases
    v_b0 = ["W1-API-01", "W1-R3-01"]
    rvi = {
        "schema": "FHS5.PLP.W1.FullRVI@1",
        "generated_at": "2026-12-03",
        "source": "原 W1 D1/D2/D3: 67 ECP + 13 cases; ACC/FUO/WP are views, not added",
        "R_required": r_required,
        "R_count": len(r_required),
        "V_B0": v_b0,
        "V_existing": [],
        "I": [],
        "B1_min": sorted(set(r_required) - set(v_b0)),
        "B1_min_count": len(set(r_required) - set(v_b0)),
        "coverage_views": {
            "ACC": 12, "FUO": 6, "WP": 6,
            "note": "views/division of labor; not additional R denominators",
        },
        "claim_ceiling": "W1_SCOPED_STOP: full R/V/I inventoried; full construction not claimed",
    }
    jwrite(DEL / "W1" / "RVI_FULL.json", rvi)
    matrix = [classify(r) for r in ecp_rows]
    counts = {}
    for row in matrix:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    jwrite(DEL / "W1" / "CONSTRUCTION_MATRIX.json", {
        "schema": "FHS5.PLP.W1.ConstructionMatrix@1",
        "source": str(CLOSURE),
        "rows": matrix,
        "count": len(matrix),
        "status_counts": counts,
        "note": "PASS_LOCAL means the local predicate has a real B0 receipt; BUILD_FIRST/NOT_ADMITTED are not PASS.",
    })
    case_status = {
        "W1-API-01": "B0_LOCAL_MAP", "W1-R3-01": "B0_LOCAL_MAP",
        "W1-HOST-01": "B0_LOCAL_MAP_CODEX", "W1-HOST-02": "B0_LOCAL_MAP_NEG",
        "W1-HOST-03": "B0_LOCAL_MAP_NEG", "W1-HERMES-01": "NOT_ADMITTED_EXTERNAL_HOST",
        "W1-ABI-01": "BUILD_FIRST", "W1-ABI-02": "BUILD_FIRST",
        "W1-SEC-01": "B0_LOCAL_MAP_SEC", "W1-R3-02": "B0_LOCAL_MAP_B1",
        "W1-R3-03": "BUILD_FIRST", "W1-R3-04": "BUILD_FIRST", "W1-R3-05": "BUILD_FIRST",
    }
    w1 = DEL / "W1" / "W1-MP"
    write(w1 / "00_ORSP.md", "\n".join([
        "# W1-MP 00 — ORSP / scoped closeout",
        "",
        "`FHS5-PLP/PH01/W1/MP` · `r1-20261203` · **`W1_SCOPED_STOP`**",
        "",
        "## Status",
        "",
        "- B0: `SCOPED_B0_QUALIFIED` but **not final accepted**; main-path acceptance is withheld.",
        "- B1: full R/V/I inventoried from 67 ECP + 13 cases; first real admission `W1-R3-02`.",
        f"- R={len(r_required)}; V_B0={len(v_b0)}; V_existing=0; I=0; B1_min={rvi['B1_min_count']}.",
        "- W1 full wave is **not** claimed. External Host/SoD and protected-effect items remain blocked.",
        "",
        "## Blocking classes",
        "",
        f"- `B0_LOCAL_MAP`: {counts.get('B0_LOCAL_MAP', 0)} ECP rows mapped to a real B0 receipt; not subtracted from B1_min.",
        f"- `BUILD_FIRST`: {counts.get('BUILD_FIRST', 0)} ECP rows requiring a real recipe.",
        f"- `NOT_ADMITTED_EXTERNAL_HOST`: {counts.get('NOT_ADMITTED_EXTERNAL_HOST', 0)} rows.",
        f"- `NOT_ADMITTED_PROTECTED_EFFECT`: {counts.get('NOT_ADMITTED_PROTECTED_EFFECT', 0)} rows.",
        "",
        "## Claim ceiling",
        "",
        "No W1 full wave, PH01 completion, W2 protected effect, S5, W3/W4, Release,",
        "or external independent acceptance.",
    ]) + "\n")
    write(w1 / "01_RECP.md", "\n".join([
        "# W1-MP 01 — RECP",
        "",
        "- Entry: `python -m plp_generic.run_b0 --out <fresh>`",
        "- B1: `python -m plp_generic.b1 --pack <Z1> --expect-manifest <pin> --case W1-R3-02 --out <receipt>`",
        "- Local status counts: " + json.dumps(counts, ensure_ascii=False),
        "- Write set: new output only; source packs read-only.",
        "- No PH02 imports; no Registry/Scheduler/Runtime server.",
        "- Remaining work is listed in `W1/CONSTRUCTION_MATRIX.json` and `W1/RVI_FULL.json`.",
    ]) + "\n")
    write(w1 / "02_OVQP.md", "\n".join([
        "# W1-MP 02 — OVQP / 13 cases",
        "",
        "| Case | Status |",
        "|---|---|",
        *[f"| {k} | {v} |" for k, v in case_status.items()],
        "",
        "`B0_LOCAL_MAP*` is a mapping to a local CODEX/product receipt, not a",
        "B1 closure credit and not subtracted from B1_min. `BUILD_FIRST` and",
        "`NOT_ADMITTED_EXTERNAL_HOST` are not PASS and are not counted as closure.",
    ]) + "\n")
    write(w1 / "03_START.md", "\n".join([
        "# W1-MP 03 — START",
        "",
        "Read `W1/RVI_FULL.json`, `W1/CONSTRUCTION_MATRIX.json`, `W1/W1-MP/00_ORSP.md`.",
        "",
        "- Do not re-run valid B0 same-position evidence.",
        "- BUILD_FIRST rows need a real entry/expected/Oracle; no fixture-only pass.",
        "- External Host rows need a real ChatGPT/Hermes with a distinct principal.",
        "- Protected-effect rows are W2/Issuer, not W1.",
    ]) + "\n")
    w1_files = []
    for name in ("00_ORSP.md", "01_RECP.md", "02_OVQP.md", "03_START.md"):
        p = w1 / name
        w1_files.append({"path": f"W1/W1-MP/{name}", "bytes": p.stat().st_size, "sha256": sha(p)})
    jwrite(w1 / "04_SOURCE_MANIFEST.json", {
        "schema": "FHS5.PLP.W1.MPSourceManifest@1",
        "Z1": "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc",
        "Z2": "7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0",
        "full_rvi": "W1/RVI_FULL.json",
        "matrix": "W1/CONSTRUCTION_MATRIX.json",
        "files": w1_files,
        "claim_ceiling": "W1_SCOPED_STOP",
    })
    ledger = []
    for sub in ("q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8", "b0", "b1"):
        for p in sorted((DEL / "EVIDENCE" / "run-final" / sub).rglob("*")):
            if p.is_file():
                ledger.append({"path": str(p.relative_to(DEL)).replace("\\", "/"),
                               "bytes": p.stat().st_size, "sha256": sha(p)})
    jwrite(w1 / "05_EVIDENCE_LEDGER.json", {
        "schema": "FHS5.PLP.W1.EvidenceLedger@1",
        "members": ledger,
        "member_count": len(ledger),
        "aggregate_sha256": hashlib.sha256(
            json.dumps(ledger, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":")).encode("utf-8")
        ).hexdigest(),
    })
    print(json.dumps({"r": len(r_required), "b1_min": rvi["B1_min_count"],
                      "counts": counts, "matrix": len(matrix)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
