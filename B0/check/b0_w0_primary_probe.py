#!/usr/bin/env python3
"""W0 PRIMARY R3-01 inspection: 34 manifest / 36 physical / 27 pack / 13 sources."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for c in iter(lambda: fh.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--primary", required=True)
    ap.add_argument("--expect-primary-sha", required=True)
    ap.add_argument("--worktree", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    root = Path(args.primary)
    sys.path.insert(0, str(Path(args.worktree) / "B0" / "impl"))
    import b0_common as c
    if c.canonical_root(str(root)) != root.resolve(strict=True):
        raise SystemExit(json.dumps({"verdict": "FAIL", "token": "ROOT_CONTAINMENT"},
                                    ensure_ascii=False))
    if sha(root / "PRIMARY_MANIFEST.json") != args.expect_primary_sha:
        raise SystemExit(json.dumps({"verdict": "FAIL", "token": "PIN_MISMATCH"},
                                    ensure_ascii=False))
    man = c.strict_json((root / "PRIMARY_MANIFEST.json").read_bytes(), "PRIMARY_MANIFEST")
    src = c.strict_json((root / "SOURCE_MANIFEST.json").read_bytes(), "SOURCE_MANIFEST")
    pack = c.strict_json((root / "PACKAGE_FILE_MANIFEST.json").read_bytes(),
                         "PACKAGE_FILE_MANIFEST")

    def verify(rows, key):
        bad = []
        for r in rows:
            p = root / r["path"]
            if not p.is_file() or p.stat().st_size != r["bytes"] or sha(p) != r["sha256"]:
                bad.append(r["path"])
        return {"count": len(rows), "bad": bad, "ok": not bad}

    prim = verify(man["files"], "path")
    sources = verify(src["sources"], "path")
    packs = verify(pack["files"], "path")
    physical = [p for p in root.rglob("*") if p.is_file()]
    stale_only = prim["bad"] == ["PRIMARY_RECEIPT.json"]
    out = {
        "schema": "FHS5.PLP.B0.W0PrimaryInspect@1",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "root": str(root),
        "primary_manifest_sha256": sha(root / "PRIMARY_MANIFEST.json"),
        "source_manifest_sha256": sha(root / "SOURCE_MANIFEST.json"),
        "package_manifest_sha256": sha(root / "PACKAGE_FILE_MANIFEST.json"),
        "primary_files": prim,
        "sources": sources,
        "pack_files": packs,
        "physical_files": len(physical),
        "physical_bytes": sum(p.stat().st_size for p in physical),
        "counts_match": prim["count"] == 34 and sources["count"] == 13
        and packs["count"] == 27 and len(physical) == 36,
        "stale_receipt": "PRIMARY_RECEIPT.json" if stale_only else None,
        "stale_token": "AUTHOR_REVIEW_PARTIAL" if stale_only else None,
        "verdict": "PASS_WITH_STALE_RECEIPT" if stale_only and sources["ok"]
        and packs["ok"] and prim["count"] == 34 and sources["count"] == 13
        and packs["count"] == 27 and len(physical) == 36 else "FAIL",
    }
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8")
    print(json.dumps({"verdict": out["verdict"], "physical": len(physical),
                      "counts": [prim["count"], sources["count"], packs["count"]]},
                     ensure_ascii=False))
    return 0 if out["verdict"].startswith("PASS") else 1


if __name__ == "__main__":
    raise SystemExit(main())
