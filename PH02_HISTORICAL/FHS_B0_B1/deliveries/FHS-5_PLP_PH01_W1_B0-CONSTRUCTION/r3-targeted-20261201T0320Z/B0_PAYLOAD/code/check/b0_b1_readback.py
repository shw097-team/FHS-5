#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Freeze the B0 immutable payload and perform the fresh B1 readback.

Two subcommands, deliberately separate:

    freeze  : hash every payload member *before* any final receipt exists
    read    : a fresh process re-reads the frozen bytes, parses them and
              constructs the concrete B1 remaining plan

The readback does not re-derive the B0 verdicts; it verifies the bytes and
consumes the recorded results.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402


def freeze(payload_root: str, out_manifest: str | None = None) -> dict:
    root = c.canonical_root(payload_root)
    members = []
    for dirpath, dirnames, filenames in __import__("os").walk(root):
        dirnames[:] = sorted(d for d in dirnames if d != "__pycache__")
        for name in sorted(filenames):
            p = Path(dirpath) / name
            rel = p.relative_to(root).as_posix()
            if rel == "PAYLOAD_MANIFEST.json":
                continue
            members.append({"path": rel, "bytes": p.stat().st_size,
                            "sha256": c.sha256_file(p)})
    members.sort(key=lambda x: x["path"])
    body = {"schema": "FHS5.PLP.B0.PayloadManifest@1",
            "b0_version": c.B0_VERSION,
            "frozen_at": c.utc_now(),
            "root": str(root),
            "member_count": len(members),
            "members": members,
            "digest_rule": "sha256 over exact bytes; manifest excludes itself",
            "member_set_sha256": c.sha256_bytes(
                "\n".join(f"{m['path']}|{m['bytes']}|{m['sha256']}" for m in members)
                .encode("utf-8"))}
    target = Path(out_manifest) if out_manifest else root / "PAYLOAD_MANIFEST.json"
    c.write_json(target, body)
    return {**body, "manifest_path": str(target),
            "manifest_sha256": c.sha256_file(target)}


B1_REMAINING = [
    {"id": "B1-W1-ECP", "predicate": "67 ECP field-level product qualification",
     "reason": "B0 verified 38 DEV + 29 OPS contract structure, not each ECP effect",
     "owner": "W1 Case Owner", "authority": "W1 full-wave grant",
     "entry": "W1/check/run_cases_nf.py", "oracle": "Z1 05 f00b... work_orders"},
    {"id": "B1-W1-CASES", "predicate": "13/13 original-case acceptance",
     "reason": "9 cases exercised; 4 originals not copied; POS originals keep executable=false",
     "owner": "W1 Case Owner", "authority": "Oracle realization freeze",
     "entry": "B0/impl/b0_case_runner.py", "oracle": "Z1 assets/oracles"},
    {"id": "B1-W1-HOST", "predicate": "21 host cells + 9 child",
     "reason": "only the CODEX local slice was observed; Installed/Bound/ActualServed unproven",
     "owner": "Host Owner", "authority": "Host entry + served raw",
     "entry": "W1/impl/host_facade.py", "oracle": "W1-HOST-01..03"},
    {"id": "B1-W1-SOD", "predicate": "distinct Checker/Consumer principal",
     "reason": "same OS principal; all acceptance is AUTHOR_SELF_CHECK",
     "owner": "Human Owner", "authority": "B0-U05 principal assignment",
     "entry": "B0/check/b0_harness.py", "oracle": "02_OVQP §2.4"},
    {"id": "B1-W1-PROJ", "predicate": "3+2 shadow to canonical switch (S5)",
     "reason": "B0 produced a shadow projection only; product ABI remains the six files",
     "owner": "PLP Owner", "authority": "separate S5 adoption",
     "entry": "B0/impl/b0_b0mp_projection.py", "oracle": "Z1 05 digest_contract"},
    {"id": "B1-W2-READ", "predicate": "W2 minimal READ/DRAFT closure",
     "reason": "W2 selector read only; 12 effect cases remain NOT_ADMITTED",
     "owner": "W2 Owner", "authority": "W2-05/W2-06 ISSUED grant",
     "entry": "B0/impl/b0_case_consumer.py w2-read", "oracle": "Z2 05 7bdc..."},
    {"id": "B1-W2-EFFECT", "predicate": "W2 protected effect",
     "reason": "no ISSUED grant; RUN-AUTH-01/RUN-EFFECT-01 not executed",
     "owner": "Original Issuer", "authority": "B0-U04",
     "entry": "W1/check/w2_receiver.py", "oracle": "W2-AUTH-01"},
    {"id": "B1-W0-HOLDS", "predicate": "W0 H01/H02/H03/H08 closure",
     "reason": "W0_INPUT_PARTIAL retained; 44 checklist reused, not re-derived",
     "owner": "W0 Case Owner", "authority": "W0 remediation",
     "entry": "G3_20261127 w0_close", "oracle": "W0 P8 1b4bbcc9..."},
    {"id": "B1-W34", "predicate": "W3 Challenge/FAR + W4 Independent/Release",
     "reason": "outside B0 scope; no claim",
     "owner": "PLP Release Owner", "authority": "W3/W4 admission",
     "entry": "N/A", "oracle": "N/A"},
]


def read(payload_root: str, manifest: str | None = None) -> dict:
    root = c.canonical_root(payload_root)
    mpath = Path(manifest) if manifest else root / "PAYLOAD_MANIFEST.json"
    man, raw = c.load_json(mpath)
    bad = []
    verified = []
    for m in man.get("members") or []:
        p = root / m["path"]
        if not p.is_file():
            bad.append({"path": m["path"], "state": "MISSING"})
            continue
        got = c.sha256_file(p)
        ok = got == m["sha256"] and p.stat().st_size == m["bytes"]
        verified.append({"path": m["path"], "ok": ok, "sha256": got})
        if not ok:
            bad.append({"path": m["path"], "state": "DIGEST_MISMATCH",
                        "recorded": m["sha256"], "actual": got})
    results_path = root / "results.json"
    if not results_path.is_file():
        results_path = root / "run" / "results.json"
    if not results_path.is_file():
        raise c.B0Error("HANDOFF_INCOMPLETE", "results.json missing")
    results, rraw = c.load_json(results_path)
    results_sha = c.sha256_bytes(rraw)
    rel_results = results_path.relative_to(root).as_posix()
    entry = next((v for v in verified if v["path"] == rel_results), None)
    if not entry or not entry["ok"]:
        raise c.B0Error("CONSUMER_UNVERIFIED", "results.json not in verified set")
    plan = []
    seen = set()
    for item in B1_REMAINING:
        key = (item["id"], item["predicate"])
        if key in seen:
            continue
        seen.add(key)
        plan.append({**item, "state": "REMAINING", "B0_verdict": "NOT_CLOSED"})
    return c.receipt(
        "FHS5.PLP.B1.Readback@1",
        action="fresh_b1_read_of_b0_payload",
        target="PAYLOAD_MANIFEST.json",
        payload_root=str(root),
        payload_manifest_sha256=c.sha256_file(mpath),
        member_count=len(man.get("members") or []),
        verified_count=len(verified),
        digest_failures=bad,
        results_sha256=results_sha,
        results_consumed=True,
        parsed_not_hashed_only=True,
        b0_run_id=results.get("run_id"),
        b0_results=(results.get("results") or {}),
        remaining_plan=plan,
        remaining_count=len(plan),
        dedup_key="id+predicate",
        formula="B1_minimum=(R_required - V_existing - V_B0) union I",
        I=[],
        readback_ok=not bad and entry["ok"],
        host="CODEX_NATIVE_LOCAL_FRESH_PROCESS",
        timestamp=c.utc_now(),
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="B0 payload freeze / B1 readback")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("freeze")
    a.add_argument("--payload-root", required=True)
    a.add_argument("--out-manifest")
    a.add_argument("--out")
    b = sub.add_parser("read")
    b.add_argument("--payload-root", required=True)
    b.add_argument("--manifest")
    b.add_argument("--out")
    args = ap.parse_args(argv)
    try:
        res = freeze(args.payload_root, args.out_manifest) if args.cmd == "freeze" \
            else read(args.payload_root, args.manifest)
    except c.B0Error as exc:
        c.emit(exc.as_dict(), args.out)
        return 2
    c.emit(res, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
