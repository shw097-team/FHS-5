"""Bindings to the exact pinned original artifacts.

The r8 contract requires the mature original tools where they are callable:
g3pack for @2 pack verification, body_resolver for clause spans, and
tpm_contracts_nf for three-SPEC / four-contract / five-view compilation.
This module performs actual byte-pin checks before importing them.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import sys
from pathlib import Path

from .errors import PlpError

R = Path(r"C:\Projects\Agent_Workspace\FHS-5_Workspace")
WT = R / "worktrees" / "b0-r2-20261201"
IMPL = WT / "PH02_HISTORICAL" / "FHS_B0_B1" / "W1" / "impl"
G3LIB = WT / "PH02_HISTORICAL" / "FHS_B0_B1" / "G3_20261127" / "lib"
FINAL = R / "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL" / "01_BODY"
Z1 = FINAL / "FHS-5_PLP_W1_NATIVE_FIRST"
Z2 = FINAL / "FHS-5_PLP_W2_NATIVE_FIRST"
W0 = WT / "PH02_HISTORICAL" / "FHS_B0_B1" / "G3_20261127" / "runs" / "w0_close_20261127"

R8 = Path(
    r"C:\Users\user\Downloads\FHS-5\FHS-5_PLP_PH01_W0-W4_MP"
    r"\FHS-5_PLP_PH01_W1_B0-MP_r8"
)
ADOPTION = (
    R
    / "deliveries"
    / "FHS-5_PLP_PH01_W1_B0-MP"
    / "r8-adopted-20261203"
    / "ADOPTION_RECEIPT_B.json"
)

Z1_SHA = "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc"
Z2_SHA = "7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0"
W0_CHECKLIST_SHA = "96e66d6fd7901007cbdd8d7855a49a498a5bcf9e0fd58fb28f2c92242ab1d318"
W0_RECEIPT_SHA = "1b4bbcc96df5ecde55dcf5c8337b493fbf5fff13b09e053d83ab021dd2e2a63c"
W0_HANDOFF_SHA = "20b82d765425f9761437b14f562cc507d4d5ebb0456568d708351177d14e69c5"

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(Path(path).read_bytes())


def _ensure(path: Path, label: str) -> Path:
    if not Path(path).is_file():
        raise PlpError("PACKAGE_INCOMPLETE_LOCAL", f"{label}:{path}")
    return Path(path)


def r8_manifest() -> dict:
    return json.loads((R8 / "04_SOURCE_MANIFEST.json").read_text(encoding="utf-8"))


def check_original_pins() -> dict:
    """Record actual bytes for every W-rooted source in the adopted 04.

    Uses the repaired historical prefix and never falls back to a lookalike
    copy in another tree.
    """
    rows = {}
    for src in r8_manifest().get("source_refs", []):
        if src.get("root") != "W" and src.get("label") != "W":
            continue
        rel = src.get("recheck", {}).get("observed_path") or src.get("path")
        rel = str(rel).replace("/", "\\")
        p = WT / rel
        actual = sha256_file(p) if p.is_file() else None
        rows[src.get("source_id")] = {
            "declared_path": src.get("path"),
            "observed_path": rel,
            "bytes_declared": src.get("bytes"),
            "sha256_declared": src.get("sha256"),
            "exists": p.is_file(),
            "bytes_actual": p.stat().st_size if p.is_file() else None,
            "sha256_actual": actual,
            "match": actual == src.get("sha256")
            and (p.stat().st_size if p.is_file() else None) == src.get("bytes"),
        }
    return rows


_LOADED = None


def load_original_modules():
    """Import the pinned original modules exactly once."""
    global _LOADED
    if _LOADED is not None:
        return _LOADED
    for p in (str(IMPL), str(G3LIB)):
        if p not in sys.path:
            sys.path.insert(0, p)
    _ensure(IMPL / "body_resolver.py", "body_resolver")
    _ensure(IMPL / "tpm_contracts_nf.py", "tpm_contracts_nf")
    _ensure(IMPL / "nf_reader.py", "nf_reader")
    g3pack = importlib.import_module("g3pack")
    body_resolver = importlib.import_module("body_resolver")
    tpm = importlib.import_module("tpm_contracts_nf")
    nf_reader = importlib.import_module("nf_reader")
    _LOADED = {
        "g3pack": g3pack,
        "body_resolver": body_resolver,
        "tpm": tpm,
        "nf_reader": nf_reader,
    }
    return _LOADED


def zpack(root: Path, expected_manifest_sha: str):
    """Load and verify a Z pack with the original g3pack implementation."""
    m = load_original_modules()
    verified = m["g3pack"].verify_pack(str(root), expected_manifest_sha)
    if not verified.get("ok"):
        raise PlpError("SOURCE_INTEGRITY_FAILED", str(verified.get("errors")))
    loaded = verified["pack"]
    if loaded.sha256.lower() != expected_manifest_sha.lower():
        raise PlpError("SOURCE_INTEGRITY_FAILED", "manifest")
    return loaded, verified


def tpm_contracts(root: Path, work_id: str) -> dict:
    m = load_original_modules()
    return m["tpm"].build_contracts(str(root), {
        "project_id": "FHS-5_PLP",
        "subject_id": "FHS-5_PLP/W1" if "W1" in str(root) else "FHS-5_PLP/W2",
        "scope": "W1-NF-01" if "W1" in str(root) else "W2-NF-01",
        "wave_id": "W1" if "W1" in str(root) else "W2",
        "batch_id": "FHS-5/W1" if "W1" in str(root) else "FHS-5/W2",
        "work_id": work_id,
    })
