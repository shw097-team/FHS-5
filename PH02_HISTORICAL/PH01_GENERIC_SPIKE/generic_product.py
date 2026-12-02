#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generic Native E2E product: stdlib-only, no FHS/SBL/3LM/HGK/Fabric imports."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


class ProductError(Exception):
    def __init__(self, token: str, detail: str = ""):
        super().__init__(token + ":" + detail)
        self.token = token
        self.detail = detail


def strict_json(path: Path) -> dict:
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ProductError("UTF8_INVALID", str(path)) from exc
    if text.startswith("\ufeff"):
        text = text[1:]
    dups = []

    def pairs(ps):
        out = {}
        for k, v in ps:
            if k in out:
                dups.append(k)
            out[k] = v
        return out

    try:
        obj = json.loads(text, object_pairs_hook=pairs)
    except Exception as exc:
        raise ProductError("SCHEMA_REJECT", str(exc)) from exc
    if dups:
        raise ProductError("SCHEMA_REJECT", "duplicate keys")
    if not isinstance(obj, dict):
        raise ProductError("SCHEMA_REJECT", "root not object")
    return obj


def canonical(obj) -> bytes:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def inside(root: Path, rel: str) -> Path:
    if not rel or rel.startswith(("/", "\\")) or ".." in rel.split("/") or ":" in rel:
        raise ProductError("PATH_OUTSIDE_ROOT", rel)
    p = (root / rel).resolve()
    try:
        p.relative_to(root.resolve())
    except ValueError as exc:
        raise ProductError("PATH_OUTSIDE_ROOT", rel) from exc
    return p


def validate(req: dict, contract: dict) -> None:
    required = set(contract["input"]["required"])
    if set(req) != required:
        raise ProductError("SCHEMA_REJECT", f"fields {sorted(set(req) ^ required)}")
    if req["case_id"] != contract["input"]["case_id"]:
        raise ProductError("SCHEMA_REJECT", "case_id")
    if req["subject"] != contract["input"]["subject"] or req["scope"] != contract["input"]["scope"]:
        raise ProductError("SCOPE_MISMATCH", "subject/scope")
    if req["effect"] not in contract["input"]["effects"]:
        raise ProductError("FORBIDDEN_EFFECT", str(req["effect"]))
    if not isinstance(req["payload"], dict) or set(req["payload"]) != {"a", "b"}:
        raise ProductError("SCHEMA_REJECT", "payload")
    if not all(isinstance(req["payload"][k], int) for k in ("a", "b")):
        raise ProductError("SCHEMA_REJECT", "payload types")


def run(request: Path, out_dir: Path, contract: Path) -> dict:
    con = strict_json(contract)
    req = strict_json(request)
    validate(req, con)
    root = out_dir.resolve()
    root.mkdir(parents=True, exist_ok=True)
    out = inside(root, "output.json")
    body = {
        "case_id": req["case_id"],
        "subject": req["subject"],
        "scope": req["scope"],
        "sum": req["payload"]["a"] + req["payload"]["b"],
        "effect_applied": False,
    }
    body["digest"] = hashlib.sha256(canonical(body)).hexdigest()
    out.write_bytes(canonical(body) + b"\n")
    return {
        "schema": "FHS5.GENERIC.RunReceipt@1",
        "case_id": req["case_id"],
        "subject": req["subject"],
        "scope": req["scope"],
        "sum": body["sum"],
        "digest": body["digest"],
        "output_path": str(out),
        "effect_applied": False,
    }


def verify(output: Path, expected_digest: str | None = None) -> dict:
    body = strict_json(output)
    got = body.pop("digest", None)
    calc = hashlib.sha256(canonical(body)).hexdigest()
    if got != calc or (expected_digest and got != expected_digest):
        raise ProductError("DIGEST_MISMATCH", f"{got}!={calc}")
    return {
        "schema": "FHS5.GENERIC.VerifyReceipt@1",
        "case_id": body["case_id"],
        "sum": body["sum"],
        "digest": got,
        "used_fields": ["case_id", "sum", "digest", "effect_applied"],
        "effect_applied": body.get("effect_applied"),
        "verified": True,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("run")
    a.add_argument("--request", required=True)
    a.add_argument("--out-dir", required=True)
    a.add_argument("--contract", required=True)
    b = sub.add_parser("verify")
    b.add_argument("--output", required=True)
    b.add_argument("--expect-digest")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "run":
            res = run(Path(args.request), Path(args.out_dir), Path(args.contract))
        else:
            res = verify(Path(args.output), args.expect_digest)
    except ProductError as exc:
        print(json.dumps({"verdict": "FAIL", "token": exc.token,
                          "detail": exc.detail}, ensure_ascii=False))
        return 2
    print(json.dumps({"verdict": "PASS", **res}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
