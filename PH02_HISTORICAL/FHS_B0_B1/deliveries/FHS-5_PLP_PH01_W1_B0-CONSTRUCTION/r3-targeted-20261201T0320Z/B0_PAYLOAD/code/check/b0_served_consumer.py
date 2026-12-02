#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fresh consumer of *served* context bytes (C6 Consumed / C8).

Consumes the bytes a host actually served, not the pack manifest: it parses
the rendered context, uses subject/scope/locators, writes a readback file and
re-hashes it.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

SUBJ = re.compile(r"^- subject_id: (.+)$", re.M)
SCOPE = re.compile(r"^- scope: (.+)$", re.M)
MANI = re.compile(r"^- manifest_sha256: (.+)$", re.M)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--served", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--consumer-id", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    raw = Path(a.served).read_bytes()
    text = raw.decode("utf-8")
    subj = SUBJ.search(text)
    scope = SCOPE.search(text)
    mani = MANI.search(text)
    if not subj or not scope or not mani:
        print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED",
                          "detail": "served bytes missing identity lines"}))
        return 2
    used = {"subject": subj.group(1).strip(), "scope": scope.group(1).strip(),
            "manifest_sha256": mani.group(1).strip(),
            "sections": text.count("\n## "), "bytes": len(raw)}
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    body = ("# consumed served context\n\n"
            + "\n".join(f"- {k}: {v}" for k, v in used.items()) + "\n")
    rb = out / "served_readback.md"
    rb.write_text(body, encoding="utf-8", newline="\n")
    if rb.read_text(encoding="utf-8") != body:
        print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED"}))
        return 2
    res = {
        "schema": "FHS5.PLP.B0.ServedConsumed@1",
        "consumer_id": a.consumer_id,
        "action": "parse_use_rendered_context",
        "target": "served/context.md",
        "used_fields": used,
        "served_sha256": sha(raw),
        "consumed_sha256": sha(body.encode("utf-8")),
        "readback_path": str(rb),
        "readback_sha256": sha(rb.read_bytes()),
        "readback_verified": True,
        "parsed_not_hashed_only": True,
        "permission_state": "NONE_GRANTED",
    }
    txt = json.dumps(res, ensure_ascii=False, indent=2) + "\n"
    if a.out:
        Path(a.out).write_text(txt, encoding="utf-8", newline="\n")
    else:
        sys.stdout.write(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
