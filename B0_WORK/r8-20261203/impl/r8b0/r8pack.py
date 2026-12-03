"""Strict reader for the adopted r8 B0-MP pack.

The pack is 00/01/02/03 plus an externally pinned 04.  This reader verifies
the exact bytes, the 22 assets, the source-set digest and the adopted 04 SHA
before exposing any text.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from .errors import PlpError
from .orig import ADOPTION, R8, sha256_bytes, sha256_file
from .strict import canonical_sha

PACK_FILES = ("00_ORSP_INDEX.md", "01_RECP.md", "02_OVQP.md", "03_START_THIN_PROMPT.md")


@dataclass
class R8Pack:
    root: Path
    manifest: dict
    manifest_sha256: str
    texts: dict[str, str]
    files: dict[str, dict]
    assets: dict[str, dict]
    source_set_sha256: str
    adaptation: dict = field(default_factory=dict)

    @property
    def subject(self) -> str:
        return str(self.manifest.get("subject_id", ""))

    @property
    def scope(self) -> str:
        return str(self.manifest.get("scope", ""))

    @property
    def profile(self) -> str:
        return str(self.manifest.get("profile", ""))

    def asset(self, rel: str) -> dict:
        if rel not in self.assets:
            raise PlpError("PACKAGE_INCOMPLETE_LOCAL", rel)
        return self.assets[rel]

    def select_wo(self, **selector: str) -> dict:
        keys = (
            "project_id",
            "subject_id",
            "scope",
            "profile",
            "wave",
            "operation_id",
            "case_id",
        )
        missing = [k for k in keys if not selector.get(k)]
        if missing:
            raise PlpError("WORK_IDENTITY_INCOMPLETE", ",".join(missing))
        rows = [
            r
            for r in self.manifest.get("work_order_refs", [])
            if all(str(r.get(k, "")) == str(selector[k]) for k in keys)
        ]
        if len(rows) != 1:
            raise PlpError("IDENTITY_MISMATCH", f"{len(rows)} rows")
        return rows[0]


def _source_set(manifest: dict) -> str:
    rows = sorted(
        f"{s.get('source_id')}|{s.get('sha256')}|{s.get('bytes')}"
        for s in manifest.get("source_refs", [])
    )
    return sha256_bytes("\n".join(rows).encode("utf-8"))


def load_r8(root: Path = R8) -> R8Pack:
    root = Path(root)
    manifest_path = root / "04_SOURCE_MANIFEST.json"
    if not manifest_path.is_file():
        raise PlpError("PACKAGE_INCOMPLETE_LOCAL", "04")
    raw = manifest_path.read_bytes()
    manifest_sha = sha256_bytes(raw)
    manifest = json.loads(raw.decode("utf-8"))
    if manifest.get("schema") != "FHS5.PLP.PH01.W1.B0MP.SourceManifest@1":
        raise PlpError("SCHEMA_UNSUPPORTED", str(manifest.get("schema")))
    if not ADOPTION.is_file():
        raise PlpError("ADOPTION_MISSING", str(ADOPTION))
    adoption = json.loads(ADOPTION.read_text(encoding="utf-8"))
    pinned = next(
        (f for f in adoption.get("pack", {}).get("files", []) if f.get("path") == "04_SOURCE_MANIFEST.json"),
        None,
    )
    if not pinned or pinned.get("sha256") != manifest_sha:
        raise PlpError("SOURCE_INTEGRITY_FAILED", "04 not pinned by adoption receipt")

    files, texts = {}, {}
    for row in manifest.get("pack_files", []):
        rel = str(row.get("path"))
        p = root / rel
        if not p.is_file():
            raise PlpError("PACKAGE_INCOMPLETE_LOCAL", rel)
        data = p.read_bytes()
        got = sha256_bytes(data)
        if len(data) != int(row.get("bytes", -1)) or got != row.get("sha256"):
            raise PlpError("SOURCE_DIGEST_MISMATCH", rel)
        files[rel] = {"path": rel, "bytes": len(data), "sha256": got, "lines": row.get("lines")}
        texts[rel] = data.decode("utf-8")
    for required in PACK_FILES:
        if required not in files:
            raise PlpError("PACKAGE_INCOMPLETE_LOCAL", required)

    assets = {}
    for row in manifest.get("assets", []):
        rel = str(row.get("path"))
        p = root / rel
        if not p.is_file():
            raise PlpError("PACKAGE_INCOMPLETE_LOCAL", rel)
        data = p.read_bytes()
        got = sha256_bytes(data)
        if len(data) != int(row.get("bytes", -1)) or got != row.get("sha256"):
            raise PlpError("SOURCE_DIGEST_MISMATCH", rel)
        assets[rel] = {**row, "actual_sha256": got}
    if len(assets) != 22:
        raise PlpError("PACKAGE_INCOMPLETE_LOCAL", f"assets={len(assets)}")

    source_set = _source_set(manifest)
    declared = manifest.get("digest_contract", {}).get("source_set_value")
    if declared and source_set != declared:
        raise PlpError("SOURCE_INTEGRITY_FAILED", "source_set")

    return R8Pack(
        root=root,
        manifest=manifest,
        manifest_sha256=manifest_sha,
        texts=texts,
        files=files,
        assets=assets,
        source_set_sha256=source_set,
        adaptation={
            "source_set_count": len(manifest.get("source_refs", [])),
            "source_set_declared": declared,
            "asset_count": len(assets),
            "pack_file_count": len(files),
        },
    )


def identity(pack: R8Pack) -> dict:
    return {
        "schema": pack.manifest.get("schema"),
        "revision": pack.manifest.get("revision"),
        "project_id": pack.manifest.get("project_id"),
        "subject_id": pack.manifest.get("subject_id"),
        "scope": pack.manifest.get("scope"),
        "profile": pack.manifest.get("profile"),
        "wave": pack.manifest.get("wave"),
        "batch": pack.manifest.get("batch"),
        "manifest_sha256": pack.manifest_sha256,
        "source_set_sha256": pack.source_set_sha256,
        "package_tree_sha256": canonical_sha(
            {
                "pack_files": sorted(
                    ((r["path"], r["bytes"], r["sha256"]) for r in pack.files.values())
                ),
                "assets": sorted(
                    ((r["path"], r["bytes"], r["actual_sha256"]) for r in pack.assets.values())
                ),
            }
        ),
    }
