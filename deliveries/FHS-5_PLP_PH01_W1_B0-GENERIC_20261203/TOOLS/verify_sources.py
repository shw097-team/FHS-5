#!/usr/bin/env python3
"""Verify the real source pins for W1_B0 Generic-only qualification.

Read-only. Prints a JSON summary and exits nonzero on any mismatch.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_manifest(root: Path) -> tuple[Path, dict]:
    matches = list(root.glob("05_*_SOURCE_MANIFEST.json"))
    if len(matches) != 1:
        raise SystemExit(f"manifest count={len(matches)} in {root}")
    return matches[0], json.loads(matches[0].read_text(encoding="utf-8"))


def verify_pack(name: str, root: Path, expected_manifest_sha: str) -> dict:
    manifest_path, manifest = load_manifest(root)
    out: dict = {
        "name": name,
        "root": str(root),
        "manifest": manifest_path.name,
        "manifest_sha256": sha256(manifest_path),
        "expected_manifest_sha256": expected_manifest_sha,
        "manifest_ok": sha256(manifest_path) == expected_manifest_sha,
        "pack_files": [],
        "assets": [],
        "errors": [],
    }
    for row in manifest.get("pack_files", []):
        path = root / row["path"]
        digest = sha256(path)
        ok = len(path.read_bytes()) == row["bytes"] and digest == row["sha256"]
        out["pack_files"].append({"path": row["path"], "ok": ok, "sha256": digest})
        if not ok:
            out["errors"].append(f"pack_file:{row['path']}")
    for row in manifest.get("assets", []):
        path = root / row["path"]
        digest = sha256(path)
        ok = len(path.read_bytes()) == row["bytes"] and digest == row["sha256"]
        out["assets"].append({"path": row["path"], "ok": ok, "sha256": digest})
        if not ok:
            out["errors"].append(f"asset:{row['path']}")
    rows = []
    for src in manifest.get("sources", []):
        # The pack's recorded formula includes every source row and renders a
        # null byte count as the literal text "None".
        rows.append(f"{src.get('id')}|{src.get('sha256')}|{src.get('bytes')}")
    calc = hashlib.sha256("\n".join(sorted(rows)).encode("utf-8")).hexdigest()
    out["source_set_sha256_calc"] = calc
    out["source_set_sha256_recorded"] = manifest.get("source_set_sha256")
    out["source_set_ok"] = calc == manifest.get("source_set_sha256")
    if not out["source_set_ok"]:
        out["errors"].append("source_set_sha256")
    out["verdict"] = "PASS" if not out["errors"] else "FAIL"
    return out


def main() -> int:
    final = Path(
        r"C:\Projects\Agent_Workspace\FHS-5_Workspace"
        r"\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY"
    )
    z1 = verify_pack(
        "Z1",
        final / "FHS-5_PLP_W1_NATIVE_FIRST",
        "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc",
    )
    z2 = verify_pack(
        "Z2",
        final / "FHS-5_PLP_W2_NATIVE_FIRST",
        "7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0",
    )
    checks = []

    def add(name: str, path: Path, expected: str | None, expected_bytes: int | None = None):
        row = {
            "name": name,
            "path": str(path),
            "exists": path.is_file(),
        }
        if path.is_file():
            got = sha256(path)
            row.update(
                {
                    "bytes": path.stat().st_size,
                    "sha256": got,
                    "expected_sha256": expected,
                    "ok": (expected is None or got == expected)
                    and (expected_bytes is None or path.stat().st_size == expected_bytes),
                }
            )
        else:
            row["ok"] = False
        checks.append(row)

    repo = Path(r"C:\Projects\Agent_Workspace\FHS-5_Workspace")
    adopted = repo / r"deliveries\FHS-5_PLP_PH01_W1_B0-MP\r2-adopted-20261130"
    add("B0MP-04", adopted / r"FHS-5_PLP_PH01_W1_B0-MP\04_SOURCE_MANIFEST.json",
        "d4b62b16bc2dded2dadaf2028376c90727e00a479d2ce545beb2d23f2d418fdd", 42875)
    add("B0MP-doc", adopted / "FHS-5_PLP_PH01_W1_B0-MP_單一實質正文_r2-adopted-20261130.md",
        None)

    wt = repo / r"worktrees\b0-r2-20261201"
    w0 = wt / r"PH02_HISTORICAL\FHS_B0_B1\G3_20261127\runs\w0_close_20261127"
    add("W0-P8-checklist", w0 / r"w1_out_pos\w1_checklist.json",
        "96e66d6fd7901007cbdd8d7855a49a498a5bcf9e0fd58fb28f2c92242ab1d318", 39439)
    add("W0-handoff", w0 / r"13\09_DELIVERY\W0_HANDOFF.md",
        "20b82d765425f9761437b14f562cc507d4d5ebb0456568d708351177d14e69c5")
    p8 = w0 / r"13\07_CONSUMER\runs\20261128T000245-5dc3792c"
    add("W0-P8-receipt", p8 / "receipt.json",
        "1b4bbcc96df5ecde55dcf5c8337b493fbf5fff13b09e053d83ab021dd2e2a63c")
    receipt_rows = []
    if p8.is_dir():
        for f in sorted(p8.rglob("*")):
            if f.is_file():
                receipt_rows.append({"path": str(f.relative_to(p8)), "bytes": f.stat().st_size,
                                     "sha256": sha256(f)})

    result = {
        "schema": "FHS5.PLP.SourceVerification@1",
        "generated_at": "2026-12-03",
        "packs": [z1, z2],
        "checks": checks,
        "p8_receipt_members": receipt_rows,
        "verdict": "PASS"
        if z1["verdict"] == z2["verdict"] == "PASS"
        and all(c.get("ok") for c in checks)
        else "FAIL",
    }
    out_path = Path(__file__).with_name("source_verification.json")
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "verdict": result["verdict"],
        "packs": {p["name"]: p["verdict"] for p in result["packs"]},
        "checks": {c["name"]: c.get("ok") for c in result["checks"]},
        "out": str(out_path),
    }, ensure_ascii=True, indent=2))
    return 0 if result["verdict"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
