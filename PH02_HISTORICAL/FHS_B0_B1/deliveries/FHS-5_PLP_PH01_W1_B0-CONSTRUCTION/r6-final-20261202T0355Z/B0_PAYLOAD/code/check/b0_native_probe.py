#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cold Native probe: resolve one clause through body_resolver only."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

WL = str(Path(__file__).resolve().parents[2] / "W1" / "impl")
sys.path.insert(0, WL)
import body_resolver as br  # noqa: E402


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", required=True)
    ap.add_argument("--path", default="01_W1_DEV_ECP.md")
    ap.add_argument("--match", default="")
    a = ap.parse_args()
    root = br.canonical_root(a.pack)
    p = br.resolve_inside(root, a.path)
    raw = br.read_bounded(p, a.path)
    text = br.decode_utf8(raw, a.path)
    clauses = br.parse_clauses(text, a.path, sha(raw))
    mname = "05_W1_SOURCE_MANIFEST.json"
    mraw = br.read_bounded(br.resolve_inside(root, mname), mname)
    man = json.loads(mraw.decode("utf-8-sig"))
    best = None
    pool = [c for c in clauses if a.match in c["heading"]] if a.match else clauses
    for c in pool:
        if c["is_heading_only"]:
            continue
        score = (2 if c["negatives"] else 0) + (1 if c["parent"] else 0) \
            + (1 if c["children"] else 0)
        if best is None or score > best[0]:
            best = (score, c)
    if not best or best[0] == 0:
        raise SystemExit("BODY_RESOLVER_UNBOUND")
    c = best[1]
    out = {"clause_id": c["clause_id"], "path": c["path"], "heading": c["heading"],
           "line_start": c["line_start"], "line_end": c["line_end"],
           "text_sha256": sha(c["text"].encode("utf-8")), "text": c["text"],
           "negatives": len(c["negatives"]), "cold": True,
           "subject": man.get("subject_id"), "scope": man.get("scope"),
           "manifest_sha256": sha(mraw),
           "python": sys.version.split()[0]}
    print(json.dumps(out, ensure_ascii=True))


if __name__ == "__main__":
    main()
