#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Strict B0-MP r2 transport checker. Read-only; no product claim."""
from __future__ import annotations
import argparse, hashlib, json, os, re, sys
from pathlib import Path

class Reject(Exception):
    def __init__(self, token, detail=""):
        self.token = token; self.detail = detail
        super().__init__(f"{token}: {detail}")

def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def no_dup(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise Reject("STRICT_JSON_REJECT", f"duplicate key {k}")
        d[k] = v
    return d

def strict_load(raw: bytes):
    def bad_const(x):
        raise Reject("STRICT_JSON_REJECT", f"non-finite {x}")
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=no_dup, parse_constant=bad_const)
    except Reject:
        raise
    except Exception as e:
        raise Reject("STRICT_JSON_REJECT", str(e))

def safe_rel(rel: str) -> str:
    if not isinstance(rel, str) or not rel:
        raise Reject("PATH_OUTSIDE_ROOT", repr(rel))
    if rel.startswith(("/", "\\")) or re.match(r"^[A-Za-z]:", rel) or rel.startswith("//"):
        raise Reject("PATH_OUTSIDE_ROOT", rel)
    parts = re.split(r"[\\/]+", rel)
    if any(p in ("", ".", "..") for p in parts):
        raise Reject("PATH_OUTSIDE_ROOT", rel)
    return os.path.join(*parts)

def verify(root: Path, mutate_member: bool = False, mutate_self: bool = False):
    mp = root / "04_SOURCE_MANIFEST.json"
    if not mp.is_file():
        raise Reject("MANIFEST_MISSING", str(mp))
    raw = mp.read_bytes()
    man = strict_load(raw)
    out = {"manifest_sha256": hashlib.sha256(raw).hexdigest(), "manifest_bytes": len(raw)}
    if man.get("manifest_self_hash") != "EXTERNAL_RECORD_ONLY" or mutate_self:
        raise Reject("SELF_HASH", str(man.get("manifest_self_hash")))
    pf = man.get("pack_files") or []
    names = [f.get("path") for f in pf]
    if len(pf) != 4 or "04_SOURCE_MANIFEST.json" in names:
        raise Reject("PACK_FILES", str(names))
    if len(set(names)) != len(names):
        raise Reject("DUPLICATE_MEMBER", str(names))
    seen = set()
    for f in pf:
        rel = safe_rel(f.get("path"))
        if rel in seen:
            raise Reject("DUPLICATE_MEMBER", rel)
        seen.add(rel)
        p = root / rel
        if not p.is_file():
            raise Reject("MEMBER_MISSING", rel)
        b = p.stat().st_size
        s = sha(p)
        want = f.get("sha256")
        if mutate_member:
            want = ("0" if want[0] != "0" else "1") + want[1:]
        if b != f.get("bytes"):
            raise Reject("MEMBER_BYTES_MISMATCH", rel)
        if s != want:
            raise Reject("MEMBER_SHA_MISMATCH", rel)
    assets = man.get("assets") or []
    if len(assets) != 22:
        raise Reject("ASSET_COUNT", str(len(assets)))
    apaths = []
    for a in assets:
        rel = safe_rel(a.get("path"))
        apaths.append(rel)
        p = root / rel
        if not p.is_file():
            raise Reject("ASSET_MISSING", rel)
        if p.stat().st_size != a.get("bytes") or sha(p) != a.get("sha256"):
            raise Reject("ASSET_SHA_MISMATCH", rel)
    if len(set(apaths)) != len(apaths):
        raise Reject("DUPLICATE_ASSET", "duplicate")
    srefs = man.get("source_refs") or []
    if len(srefs) != 43:
        raise Reject("SOURCE_REF_COUNT", str(len(srefs)))
    ids = [s.get("source_id") for s in srefs]
    if len(set(ids)) != len(ids):
        raise Reject("DUPLICATE_SOURCE_ID", "duplicate")
    for s in srefs:
        if not re.fullmatch(r"[0-9a-f]{64}", str(s.get("sha256"))):
            raise Reject("SOURCE_SHA_FORMAT", str(s.get("source_id")))
    wo = man.get("work_order_refs") or []
    keys = ("project_id","subject_id","scope","profile","wave","operation_id","case_id")
    if len(wo) != 25:
        raise Reject("WO_COUNT", str(len(wo)))
    if len({tuple(str(w.get(k)) for k in keys) for w in wo}) != 25:
        raise Reject("WO_DUPLICATE", "duplicate")
    if len(man.get("target_case_ids") or []) != 11:
        raise Reject("CASE_COUNT", str(len(man.get("target_case_ids") or [])))
    if man.get("adoption", {}).get("state") != "ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION":
        raise Reject("ADOPTION_STATE", str(man.get("adoption", {}).get("state")))
    out.update({"pack_files": 4, "assets": len(assets), "source_refs": len(srefs),
                "work_orders": len(wo), "target_cases": len(man.get("target_case_ids") or []),
                "adoption": man["adoption"]["state"], "verdict": "PASS"})
    return out

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", required=True)
    ap.add_argument("--out")
    args = ap.parse_args(argv)
    root = Path(args.pack)
    results = {}
    try:
        results["positive"] = verify(root)
        results["negative_member"] = "REJECTED"
        try:
            verify(root, mutate_member=True)
        except Reject as e:
            results["negative_member"] = e.token
        results["negative_self"] = "REJECTED"
        try:
            verify(root, mutate_self=True)
        except Reject as e:
            results["negative_self"] = e.token
        results["negative_dup"] = "REJECTED"
        try:
            strict_load(b'{"a":1,"a":2}')
        except Reject as e:
            results["negative_dup"] = e.token
        results["negative_traversal"] = "REJECTED"
        try:
            safe_rel("../outside")
        except Reject as e:
            results["negative_traversal"] = e.token
        results["verdict"] = "PASS"
        code = 0
    except Reject as e:
        results = {"verdict": "FAIL", "token": e.token, "detail": e.detail}
        code = 2
    text = json.dumps(results, ensure_ascii=False, indent=2) + "\n"
    sys.stdout.write(text)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8", newline="\n")
    return code

if __name__ == "__main__":
    raise SystemExit(main())
