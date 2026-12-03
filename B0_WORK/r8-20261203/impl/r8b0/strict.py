"""Strict byte/JSON/path helpers shared by the product."""
from __future__ import annotations

import hashlib
import json
import os
import stat
from pathlib import Path
from typing import Any

from .errors import PlpError, fail

MAX_FILE_BYTES = 8 * 1024 * 1024
MAX_FILES = 256
MAX_LINES = 100_000


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_json(obj: Any) -> bytes:
    return json.dumps(
        obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")


def canonical_sha(obj: Any) -> str:
    return sha256_bytes(canonical_json(obj))


def _pairs(pairs):
    out = {}
    seen = set()
    for key, value in pairs:
        if key in seen:
            fail("STRICT_JSON_REJECT", f"duplicate key: {key}")
        seen.add(key)
        out[key] = value
    return out


def _reject_constant(value: str):
    fail("STRICT_JSON_REJECT", f"non-finite number: {value}")


def strict_json_bytes(raw: bytes, where: str = "") -> dict:
    if len(raw) > MAX_FILE_BYTES:
        fail("OVERSIZE_FILE", where)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail("UTF8_INVALID", f"{where}: {exc}")
    if text.startswith("\ufeff"):
        text = text[1:]
    try:
        obj = json.loads(
            text,
            object_pairs_hook=_pairs,
            parse_constant=_reject_constant,
        )
    except PlpError:
        raise
    except Exception as exc:  # noqa: BLE001 - map parser errors to a stable token
        fail("STRICT_JSON_REJECT", f"{where}: {exc}")
    if not isinstance(obj, dict):
        fail("STRICT_JSON_REJECT", f"{where}: root is not an object")
    return obj


def strict_json_file(path: Path) -> dict:
    if not path.is_file():
        fail("PACKAGE_INCOMPLETE_LOCAL", str(path))
    return strict_json_bytes(path.read_bytes(), str(path))


def is_reparse(path: Path) -> bool:
    try:
        attrs = path.stat(follow_symlinks=False).st_file_attributes
    except OSError:
        return False
    return bool(attrs & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def _bad_rel(rel: str) -> bool:
    if not rel or "\x00" in rel:
        return True
    if rel.startswith(("/", "\\")):
        return True
    if len(rel) >= 2 and rel[1] == ":":
        return True
    if rel.startswith("\\\\") or rel.startswith("//"):
        return True
    if ":" in rel:
        # ADS and drive-relative forms are never legitimate pack members.
        return True
    parts = rel.replace("\\", "/").split("/")
    return any(part in ("", ".", "..") for part in parts)


def safe_join(root: Path, rel: str) -> Path:
    """Resolve a pack-relative path inside root, rejecting escapes/reparse."""
    if _bad_rel(rel):
        fail("PATH_OUTSIDE_ROOT", rel)
    root = root.resolve()
    candidate = (root / rel).resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        fail("PATH_OUTSIDE_ROOT", rel)
    for parent in [candidate, *candidate.parents]:
        if parent == root.parent:
            break
        if is_reparse(parent):
            fail("PATH_OUTSIDE_ROOT", f"reparse: {parent}")
        if parent == root:
            break
    return candidate


def read_bounded(path: Path, *, limit: int = MAX_FILE_BYTES) -> bytes:
    if not path.is_file():
        fail("PACKAGE_INCOMPLETE_LOCAL", str(path))
    if is_reparse(path):
        fail("PATH_OUTSIDE_ROOT", str(path))
    size = path.stat().st_size
    if size > limit:
        fail("OVERSIZE_FILE", f"{path} ({size} > {limit})")
    before = path.stat()
    raw = path.read_bytes()
    after = path.stat()
    if before.st_size != after.st_size or before.st_mtime_ns != after.st_mtime_ns:
        fail("TOCTOU_DRIFT", str(path))
    return raw


def decode_utf8(raw: bytes, where: str = "") -> str:
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail("UTF8_INVALID", f"{where}: {exc}")
