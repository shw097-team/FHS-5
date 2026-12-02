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
CLINE_S = re.compile(r"^- line_start: (\d+)$", re.M)
CLINE_E = re.compile(r"^- line_end: (\d+)$", re.M)
CPATH = re.compile(r"^- path: (.+)$", re.M)
BLOCK = re.compile(r"## CLAUSE TEXT\n\n(.*?)\n\nEND CLAUSE TEXT", re.S)
OPBLOCK = re.compile(r"## OPERATION EXPECTED\n\n(.*?)\n\nEND OPERATION EXPECTED",
                     re.S)
OPLINE = re.compile(r"^- ([a-z_]+): (.*)$", re.M)
ROW = re.compile(
    r"^\|\s*`([a-z_][a-z0-9_]*)\(([^`]*)`\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$")
TOKEN = re.compile(r"\b([A-Z][A-Z0-9_]{3,})\b")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _reject(token: str, detail: str) -> tuple[int, dict]:
    return 2, {"result": "REJECT", "token": token, "detail": detail}


def parse_rows(clause_text: str) -> dict[str, dict]:
    rows: dict[str, dict] = {}
    for line in clause_text.splitlines():
        m = ROW.match(line)
        if not m:
            continue
        api, args, response, failure = m.groups()
        rows[api] = {
            "api": api,
            "args": args.strip(),
            "response": response.strip(),
            "failure": failure.strip(),
            "failure_tokens": [t for t in TOKEN.findall(failure)
                               if t not in ("API",)],
            "line": line,
            "line_sha256": sha(line.encode("utf-8")),
        }
    return rows


def decide(clause_text: str, op: dict) -> tuple[bool, dict]:
    rows = parse_rows(clause_text)
    api = op.get("api", "")
    want_resp = [x.strip() for x in op.get("response_terms", "").split(",")
                 if x.strip()]
    want_fail = [x.strip() for x in op.get("failure_tokens", "").split(",")
                 if x.strip()]
    row = rows.get(api)
    checks = {
        "api_row_found": bool(row),
        "response_terms_declared": False,
        "failure_tokens_declared": False,
        "failure_token_exclusive": False,
    }
    if not row:
        return False, {"checks": checks, "rows_seen": sorted(rows),
                       "api": api}
    low = row["response"].lower()
    checks["response_terms_declared"] = all(t.lower() in low for t in want_resp)
    checks["failure_tokens_declared"] = all(
        t in row["failure_tokens"] for t in want_fail)
    others = set()
    for name, other in rows.items():
        if name != api:
            others.update(other["failure_tokens"])
    checks["failure_token_exclusive"] = all(t not in others for t in want_fail)
    ok = all(checks.values())
    return ok, {
        "checks": checks,
        "api": api,
        "row_sha256": row["line_sha256"],
        "row": row["line"],
        "row_failure_tokens": row["failure_tokens"],
        "wanted_failure_tokens": want_fail,
        "wanted_response_terms": want_resp,
        "rows_seen": sorted(rows),
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--served", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--consumer-id", required=True)
    ap.add_argument("--expected-served-sha")
    ap.add_argument("--expect-subject")
    ap.add_argument("--expect-scope")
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
    if a.expect_subject and used["subject"] != a.expect_subject:
        print(json.dumps({"result": "REJECT", "token": "SUBJECT_MISMATCH",
                          "detail": used["subject"]}))
        return 2
    if a.expect_scope and used["scope"] != a.expect_scope:
        print(json.dumps({"result": "REJECT", "token": "SCOPE_MISMATCH",
                          "detail": used["scope"]}))
        return 2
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
    opblock = OPBLOCK.search(text)
    if not opblock:
        print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED",
                          "detail": "operation expected block missing"}))
        return 2
    op = {m.group(1): m.group(2).strip()
          for m in OPLINE.finditer(opblock.group(1))}
    ok, decision = decide(clause_text, op)
    if not ok:
        print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED",
                          "detail": json.dumps(decision, ensure_ascii=False)}))
        return 2
    used.update({
        "api": decision["api"],
        "response_terms": op.get("response_terms", ""),
        "failure_tokens": op.get("failure_tokens", ""),
        "row_sha256": decision["row_sha256"],
        "row_failure_tokens": decision["row_failure_tokens"],
        "semantic_rule": "clause table row-specific api/failure/response",
    })
    used["semantic_ok"] = True
    used["clause_text_bytes"] = len(clause_text.encode("utf-8"))
    used["clause_text_used"] = True
    mp = CPATH.search(text)
    if mp:
        used["path"] = mp.group(1).strip()
    ms, me = CLINE_S.search(text), CLINE_E.search(text)
    if ms and me:
        used["line_start"] = int(ms.group(1))
        used["line_end"] = int(me.group(1))
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    body = ("# consumed served bytes (clause-table decision)\n\n"
            + "\n".join(f"- {k}: {v}" for k, v in used.items()) + "\n")
    rb = out / "served_readback.md"
    rb.write_text(body, encoding="utf-8", newline="\n")
    if rb.read_text(encoding="utf-8") != body:
        print(json.dumps({"result": "REJECT", "token": "CONSUMER_UNVERIFIED"}))
        return 2
    res = {
        "schema": "FHS5.PLP.B0.ServedConsumed@3",
        "consumer_id": a.consumer_id,
        "action": "decide_named_clause_table_row",
        "target": used["clause_id"],
        "used_fields": used,
        "served_sha256": served_sha,
        "consumed_sha256": sha(body.encode("utf-8")),
        "readback_path": str(rb),
        "readback_sha256": sha(rb.read_bytes()),
        "readback_verified": True,
        "parsed_not_hashed_only": True,
        "decision": decision,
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
