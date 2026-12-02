#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fresh consumer of served bytes with named Clause / WorkOrder / Case.

It must actually use the named semantics: parse the work order, case id,
clause id and the exact clause text, re-hash that text and compare it with
the served digest.  Identity/hash/section-count alone is not consumption.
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
WO = re.compile(r"^- work_order: (.+)$", re.M)
CASE = re.compile(r"^- case_id: (.+)$", re.M)
CLAUSE = re.compile(r"^- clause_id: (.+)$", re.M)
CTEXT_SHA = re.compile(r"^- clause_text_sha256: ([0-9a-f]{64})$", re.M)
BLOCK = re.compile(r"## CLAUSE TEXT\n\n(.*?)\n\nEND CLAUSE TEXT", re.S)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--served", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--consumer-id", required=True)
    ap.add_argument("--expected-served-sha")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    raw = Path(a.served).read_bytes()
    served_sha = sha(raw)
    if a.expected_served_sha and served_sha != a.expected_served_sha:
        print(json.dumps({"result": "REJECT", "token": "SERVED_STALE",
                          "detail": f"{served_sha} != {a.expected_served_sha}"}))
        return 2
    text = raw.decode("utf-8")
    fields = {"subject": SUBJ, "scope": SCOPE, "manifest_sha256": MANI,
              "work_order": WO, "case_id": CASE, "clause_id": CLAUSE,
              "clause_text_sha256": CTEXT_SHA}
    used = {}
    for k, rx in fields.items():
        m = rx.search(text)
        if not m:
            print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED",
                              "detail": "served bytes missing " + k}))
            return 2
        used[k] = m.group(1).strip()
    block = BLOCK.search(text)
    if not block:
        print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED",
                          "detail": "clause text block missing"}))
        return 2
    clause_text = block.group(1).rstrip("\n")
    got = sha(clause_text.encode("utf-8"))
    if got != used["clause_text_sha256"]:
        print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED",
                          "detail": f"clause text sha {got}"}))
        return 2
    rules = {"W1-API-01": ["inspect_package", "explain_slice",
                           "render_agent_context", "compare_context"]}
    need = rules.get(used.get("case_id"), [])
    hits = [w for w in need if w in clause_text]
    if need and len(hits) != len(need):
        print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED",
                          "detail": "semantic miss " + ",".join(set(need) - set(hits))}))
        return 2
    used["semantic_rule"] = f"{used.get('case_id')} requires {need}" if need else "none"
    used["semantic_ok"] = True
    used["clause_text_bytes"] = len(clause_text.encode("utf-8"))
    used["clause_text_used"] = True
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    body = ("# consumed served bytes (named semantics)\n\n"
            + "\n".join(f"- {k}: {v}" for k, v in used.items()) + "\n")
    rb = out / "served_readback.md"
    rb.write_text(body, encoding="utf-8", newline="\n")
    if rb.read_text(encoding="utf-8") != body:
        print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED"}))
        return 2
    res = {
        "schema": "FHS5.PLP.B0.ServedConsumed@2",
        "consumer_id": a.consumer_id,
        "action": "use_named_clause_workorder_case",
        "target": used["clause_id"],
        "used_fields": used,
        "served_sha256": served_sha,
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
