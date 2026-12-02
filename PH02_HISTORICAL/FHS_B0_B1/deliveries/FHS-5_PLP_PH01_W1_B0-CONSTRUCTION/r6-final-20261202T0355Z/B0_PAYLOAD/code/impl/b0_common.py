#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FHS-5 W1 B0 construction support library.

Every B0 build task (B0-BUILD-01..07) uses this module so that identity,
strict JSON, digest and receipt rules are shared instead of re-implemented.

The module is a *construction adapter*: it never relaxes a reader schema
gate, never writes to a canonical pack, and never issues a grant.
"""
from __future__ import annotations

import hashlib
import json
import os
import stat
import sys
import time
import uuid
from pathlib import Path

B0_SCHEMA = "FHS5.PLP.B0.Qualification@1"
B0_VERSION = "b0-r2-20261201"
FILE_ATTRIBUTE_REPARSE_POINT = 0x400
MAX_FILE_BYTES = 8 * 1024 * 1024


# --------------------------------------------------------------- bootstrap
def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _candidate_impl_roots() -> list[Path]:
    roots = []
    env = os.environ.get("B0_IMPL_ROOTS")
    if env:
        roots.extend(Path(p) for p in env.split(os.pathsep) if p)
    rr = repo_root()
    roots.append(rr / "W1" / "impl")
    roots.append(rr / "G3_20261127" / "lib")
    return [p for p in roots if p.is_dir()]


def bootstrap() -> dict:
    added = []
    for p in reversed(_candidate_impl_roots()):
        s = str(p)
        if s not in sys.path:
            sys.path.insert(0, s)
            added.append(s)
    return {"repo_root": str(repo_root()), "sys_path_added": added}


BOOT = bootstrap()


# ---------------------------------------------------------------- errors
class B0Error(Exception):
    """Typed refusal.  The token is the evidence; nothing is inferred."""

    def __init__(self, token: str, detail: str = ""):
        self.token = token
        self.detail = detail
        super().__init__(f"{token}: {detail}")

    def as_dict(self) -> dict:
        return {"result": "REJECT", "token": self.token, "detail": self.detail}


# ---------------------------------------------------------------- digests
def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: os.PathLike | str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def digest_tree(root: os.PathLike | str, rels: list[str]) -> dict:
    root = Path(root)
    rows = []
    for rel in sorted(rels):
        p = root / rel
        rows.append(f"{rel}|{p.stat().st_size}|{sha256_file(p)}")
    return {"rows": rows, "sha256": sha256_bytes("\n".join(rows).encode("utf-8"))}


def digest_dir(root: os.PathLike | str) -> dict:
    root = Path(root)
    rels = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in (".git", "__pycache__"))
        for name in sorted(filenames):
            rels.append((Path(dirpath) / name).relative_to(root).as_posix())
    out = digest_tree(root, rels)
    out["count"] = len(rels)
    return out


def canon(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def canon_sha(obj) -> str:
    return sha256_bytes(canon(obj).encode("utf-8"))


# ------------------------------------------------------------------- time
def utc_now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def run_id() -> str:
    return time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()) + "-" + uuid.uuid4().hex[:8]


# ------------------------------------------------------------- json / text
def strict_json(raw: bytes, label: str = "<json>") -> dict:
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise B0Error("UTF8_INVALID", label) from exc
    if text.startswith("\ufeff"):
        text = text[1:]
    dups: list[str] = []

    def pairs(ps):
        out = {}
        for k, v in ps:
            if k in out:
                dups.append(k)
            out[k] = v
        return out

    def bad(x):
        raise B0Error("STRICT_JSON_REJECT", f"non-finite {x}")

    try:
        obj = json.loads(text, object_pairs_hook=pairs, parse_constant=bad)
    except B0Error:
        raise
    except Exception as exc:
        raise B0Error("STRICT_JSON_REJECT", f"{label}: {exc}") from exc
    if dups:
        raise B0Error("STRICT_JSON_REJECT", f"{label}: duplicate keys {sorted(set(dups))}")
    if not isinstance(obj, dict):
        raise B0Error("STRICT_JSON_REJECT", f"{label}: root is not an object")
    return obj


def load_json(path: os.PathLike | str, label: str | None = None) -> tuple[dict, bytes]:
    p = Path(path)
    raw = p.read_bytes()
    return strict_json(raw, label or p.name), raw


def write_json(path: os.PathLike | str, obj) -> str:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    p.write_text(text, encoding="utf-8", newline="\n")
    return sha256_bytes(text.encode("utf-8"))


def write_text(path: os.PathLike | str, text: str) -> str:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    return sha256_bytes(text.encode("utf-8"))


# --------------------------------------------------------------- path safety
def _is_reparse(st: os.stat_result) -> bool:
    return bool(int(getattr(st, "st_file_attributes", 0)) & FILE_ATTRIBUTE_REPARSE_POINT)


def canonical_root(root: os.PathLike | str) -> Path:
    p = Path(root)
    if not p.exists():
        raise B0Error("PACK_INCOMPLETE_LOCAL", f"root not found: {p}")
    rp = p.resolve(strict=True)
    st = os.stat(rp)
    if _is_reparse(st):
        raise B0Error("PATH_OUTSIDE_ROOT", "root is a reparse point")
    if not stat.S_ISDIR(st.st_mode):
        raise B0Error("PACK_INCOMPLETE_LOCAL", f"not a directory: {rp}")
    return rp


def check_relative(rel: str) -> list[str]:
    """Reject everything that can escape a canonical root."""
    if not isinstance(rel, str) or not rel:
        raise B0Error("PATH_OUTSIDE_ROOT", "empty relative path")
    if "\x00" in rel:
        raise B0Error("PATH_OUTSIDE_ROOT", "NUL in path")
    if "\\" in rel:
        raise B0Error("PATH_OUTSIDE_ROOT", "backslash path")
    if rel.startswith("//"):
        raise B0Error("PATH_OUTSIDE_ROOT", "UNC path")
    if rel.startswith("/"):
        raise B0Error("PATH_OUTSIDE_ROOT", "absolute path")
    if ":" in rel:
        raise B0Error("PATH_OUTSIDE_ROOT", "drive or ADS path")
    parts = rel.split("/")
    if any(p in ("", ".", "..") for p in parts):
        raise B0Error("PATH_OUTSIDE_ROOT", "dot segment")
    return parts


def resolve_inside(root: Path, rel: str) -> Path:
    parts = check_relative(rel)
    cur = root
    for part in parts:
        nxt = cur / part
        if not nxt.exists():
            raise B0Error("PACK_INCOMPLETE_LOCAL", rel)
        st = os.stat(nxt, follow_symlinks=False)
        if stat.S_ISLNK(st.st_mode) or _is_reparse(st):
            raise B0Error("PATH_OUTSIDE_ROOT", f"link/reparse at {part}")
        try:
            nxt.resolve(strict=True).relative_to(root)
        except ValueError as exc:
            raise B0Error("PATH_OUTSIDE_ROOT", rel) from exc
        cur = nxt
    return cur.resolve(strict=True)


def read_bounded(path: Path, rel: str) -> bytes:
    st = os.stat(path)
    if not stat.S_ISREG(st.st_mode):
        raise B0Error("PATH_OUTSIDE_ROOT", f"not a regular file: {rel}")
    if _is_reparse(st):
        raise B0Error("PATH_OUTSIDE_ROOT", f"reparse file: {rel}")
    if st.st_size > MAX_FILE_BYTES:
        raise B0Error("OVERSIZE_FILE", f"{rel}: {st.st_size}")
    return path.read_bytes()


# ---------------------------------------------------------------- receipts
def receipt(schema: str, **fields) -> dict:
    base = {
        "schema": schema,
        "b0_version": B0_VERSION,
        "generated_at": utc_now(),
        "permission_state": "NONE_GRANTED",
    }
    base.update(fields)
    return base


def identity_block(**kw) -> dict:
    return {
        "project_id": kw.get("project_id"),
        "subject_id": kw.get("subject_id"),
        "scope": kw.get("scope"),
        "profile": kw.get("profile"),
        "wave_id": kw.get("wave_id"),
        "host": kw.get("host", "CODEX_NATIVE_LOCAL"),
        "principal": kw.get("principal"),
    }


def emit(obj, out: str | None) -> None:
    text = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    if out:
        write_text(out, text)
    else:
        sys.stdout.write(text)
