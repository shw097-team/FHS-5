"""Load and verify one real PLP control pack."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .errors import PlpError, fail
from .strict import (
    MAX_FILES,
    canonical_sha,
    decode_utf8,
    read_bounded,
    safe_join,
    sha256_bytes,
    sha256_file,
    strict_json_file,
)

SEVEN_KEYS = (
    "project_id",
    "subject_id",
    "scope",
    "profile",
    "wave",
    "operation_id",
    "case_id",
)


@dataclass(frozen=True)
class PackFile:
    role: str
    relpath: str
    text: str
    raw: bytes
    sha256: str


@dataclass
class Pack:
    root: Path
    manifest_path: Path
    manifest: dict
    manifest_sha256: str
    files: dict[str, PackFile]
    assets: dict[str, dict]
    source_set_sha256: str
    package_tree_sha256: str
    identity: dict = field(default_factory=dict)

    @property
    def subject(self) -> str:
        return str(self.manifest.get("subject_id", ""))

    @property
    def scope(self) -> str:
        return str(self.manifest.get("scope", ""))

    @property
    def profile(self) -> str:
        return str(self.manifest.get("profile", ""))

    def select_work_order(self, **selector: str) -> dict:
        missing = [k for k in SEVEN_KEYS if not selector.get(k)]
        if missing:
            fail("WORK_IDENTITY_INCOMPLETE", ",".join(missing))
        rows = []
        for row in self.manifest.get("work_orders", []):
            if all(str(row.get(k, "")) == str(selector[k]) for k in SEVEN_KEYS):
                rows.append(row)
        if not rows:
            fail("IDENTITY_MISMATCH", "no work order for selector")
        if len(rows) > 1:
            fail("IDENTITY_MISMATCH", f"{len(rows)} work orders for selector")
        return rows[0]

    def case(self, case_id: str) -> dict:
        rows = [c for c in self.manifest.get("cases", []) if c.get("case_id") == case_id]
        if len(rows) != 1:
            fail("PACKAGE_INCOMPLETE_LOCAL", f"case {case_id}: {len(rows)} rows")
        return rows[0]

    def asset(self, relpath: str) -> dict:
        for row in self.manifest.get("assets", []):
            if row.get("path") == relpath:
                return row
        fail("PACKAGE_INCOMPLETE_LOCAL", relpath)


def _pack_role(name: str) -> str:
    for role, marker in (
        ("PI_PD", "_PI_PD.md"),
        ("DEV_ECP", "_DEV_ECP.md"),
        ("OPS_ECP", "_OPS_ECP.md"),
        ("TQAEP", "_TQAEP.md"),
        ("START", "_START_THIN_PROMPT.md"),
    ):
        if name.endswith(marker):
            return role
    return name


def _source_rows(manifest: dict) -> list[str]:
    # The pack's own recorded formula: every source row, bytes None rendered
    # literally, sorted, joined by LF.
    return sorted(
        f"{row.get('id')}|{row.get('sha256')}|{row.get('bytes')}"
        for row in manifest.get("sources", [])
    )


def load_pack(root: str | Path, expected_manifest_sha256: str | None = None) -> Pack:
    root = Path(root).resolve()
    if not root.is_dir():
        fail("PACKAGE_INCOMPLETE_LOCAL", str(root))
    candidates = sorted(root.glob("05_*_SOURCE_MANIFEST.json"))
    if len(candidates) != 1:
        fail("PACKAGE_INCOMPLETE_LOCAL", f"manifest count={len(candidates)}")
    manifest_path = candidates[0]
    raw_manifest = read_bounded(manifest_path)
    manifest_sha = sha256_bytes(raw_manifest)
    if expected_manifest_sha256 and manifest_sha.lower() != expected_manifest_sha256.lower():
        fail("SOURCE_INTEGRITY_FAILED", f"manifest sha {manifest_sha}")
    manifest = strict_json_file(manifest_path)
    schema = str(manifest.get("schema", ""))
    if not schema.startswith("FHS5.PLP."):
        fail("SCHEMA_UNSUPPORTED", schema)
    if manifest.get("subject_id") is None or manifest.get("scope") is None:
        fail("IDENTITY_MISMATCH", "subject/scope missing")

    files: dict[str, PackFile] = {}
    pack_rows = manifest.get("pack_files", [])
    if len(pack_rows) > MAX_FILES:
        fail("OVERSIZE_FILE", "too many pack files")
    for row in pack_rows:
        rel = str(row.get("path", ""))
        path = safe_join(root, rel)
        raw = read_bounded(path)
        digest = sha256_bytes(raw)
        if len(raw) != int(row.get("bytes", -1)) or digest != row.get("sha256"):
            fail("SOURCE_DIGEST_MISMATCH", rel)
        files[_pack_role(path.name)] = PackFile(
            role=_pack_role(path.name),
            relpath=rel,
            text=decode_utf8(raw, rel),
            raw=raw,
            sha256=digest,
        )
    for required in ("PI_PD", "DEV_ECP", "OPS_ECP", "TQAEP", "START"):
        if required not in files:
            fail("PACKAGE_INCOMPLETE_LOCAL", f"missing {required}")

    assets: dict[str, dict] = {}
    for row in manifest.get("assets", []):
        rel = str(row.get("path", ""))
        path = safe_join(root, rel)
        raw = read_bounded(path)
        digest = sha256_bytes(raw)
        if len(raw) != int(row.get("bytes", -1)) or digest != row.get("sha256"):
            fail("SOURCE_DIGEST_MISMATCH", rel)
        assets[rel] = {**row, "actual_sha256": digest}

    source_set = sha256_bytes("\n".join(_source_rows(manifest)).encode("utf-8"))
    recorded = manifest.get("source_set_sha256")
    if recorded and source_set != recorded:
        fail("SOURCE_INTEGRITY_FAILED", f"source_set {source_set}")

    tree = {
        "manifest_sha256": manifest_sha,
        "pack_files": [
            {"path": f.relpath, "bytes": len(f.raw), "sha256": f.sha256}
            for f in sorted(files.values(), key=lambda x: x.relpath)
        ],
        "assets": [
            {"path": p, "bytes": a["bytes"], "sha256": a["actual_sha256"]}
            for p, a in sorted(assets.items())
        ],
    }
    return Pack(
        root=root,
        manifest_path=manifest_path,
        manifest=manifest,
        manifest_sha256=manifest_sha,
        files=files,
        assets=assets,
        source_set_sha256=source_set,
        package_tree_sha256=canonical_sha(tree),
        identity={
            "project_id": manifest.get("project_id"),
            "subject_id": manifest.get("subject_id"),
            "scope": manifest.get("scope"),
            "profile": manifest.get("profile"),
            "wave": manifest.get("wave_id"),
            "batch_id": manifest.get("batch_id"),
            "manifest_sha256": manifest_sha,
            "source_set_sha256": source_set,
            "package_tree_sha256": canonical_sha(tree),
        },
    )


def verify_manifest_member(pack: Pack, relpath: str, expected_sha256: str) -> dict:
    path = safe_join(pack.root, relpath)
    digest = sha256_file(path)
    if digest != expected_sha256:
        fail("SOURCE_DIGEST_MISMATCH", relpath)
    return {"path": relpath, "sha256": digest, "ok": True}


def summarize_manifest(manifest: dict) -> dict:
    return {
        "schema": manifest.get("schema"),
        "project_id": manifest.get("project_id"),
        "subject_id": manifest.get("subject_id"),
        "scope": manifest.get("scope"),
        "profile": manifest.get("profile"),
        "wave_id": manifest.get("wave_id"),
        "case_count": manifest.get("case_count", len(manifest.get("cases", []))),
        "asset_count": len(manifest.get("assets", [])),
        "pack_file_count": len(manifest.get("pack_files", [])),
    }
