#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B0-BUILD-04 - B0 case consumer (C2 / C8).

Consumes the B0-MP baseline (02_OVQP A layer + 04 asset pins) as a case
checklist and performs a typed W2 READ (never an effect).  Wrong asset bytes
are ``ORACLE_DRIFT``; a wrong W2 scope is ``SCOPE_MISMATCH``.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

import b0_common as c

c.bootstrap()

import g3pack  # noqa: E402

CASE_ROW = re.compile(r"^\|\s*`(W1-[A-Z0-9]+-\d{2})`\s*\|(.+)\|\s*$")
SHA64 = re.compile(r"\b([0-9a-f]{64})\b")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _verify_pack_files(b0: Path, man: dict, expect_sha: str | None) -> str:
    raw = (b0 / "04_SOURCE_MANIFEST.json").read_bytes()
    got = sha256_bytes(raw)
    if expect_sha and got != expect_sha:
        raise c.B0Error("SOURCE_DIGEST_MISMATCH", f"04 {got}")
    for f in man.get("pack_files") or []:
        rel = f["path"]
        data = c.read_bounded(c.resolve_inside(b0, rel), rel)
        if len(data) != f.get("bytes") or sha256_bytes(data) != f.get("sha256"):
            raise c.B0Error("SOURCE_DIGEST_MISMATCH", rel)
    return got


def _verify_assets(b0: Path, man: dict) -> dict:
    out = {}
    for a in man.get("assets") or []:
        rel = a["path"]
        data = c.read_bounded(c.resolve_inside(b0, rel), rel)
        if len(data) != a.get("bytes") or sha256_bytes(data) != a.get("sha256"):
            raise c.B0Error("ORACLE_DRIFT", rel)
        out.setdefault(a.get("case_id"), {})[a.get("role")] = a
    return out


def _ovqp_rows(text: str) -> dict:
    out = {}
    for line in text.splitlines():
        m = CASE_ROW.match(line.strip())
        if not m:
            continue
        cells = [x.strip() for x in m.group(2).split("|")]
        if len(cells) < 6:
            continue
        out[m.group(1)] = {
            "kind": cells[0], "expected": cells[1], "neg": cells[2],
            "fixture_prefix": cells[3].strip("`").rstrip("…"),
            "oracle_prefix": cells[4].strip("`").rstrip("…"),
            "asset_copied": cells[5],
        }
    return out


def checklist(b0_root: str, out_dir: str, expect_sha: str | None) -> dict:
    b0 = c.canonical_root(b0_root)
    man, raw = c.load_json(b0 / "04_SOURCE_MANIFEST.json")
    got = _verify_pack_files(b0, man, expect_sha)
    assets = _verify_assets(b0, man)
    ovqp = c.read_bounded(c.resolve_inside(b0, "02_OVQP.md"), "02_OVQP.md").decode("utf-8")
    rows = _ovqp_rows(ovqp)

    target = [cid for cid in man.get("target_case_ids") or [] if cid.startswith("W1-")]
    detail, problems = [], []
    for cid in sorted(target):
        row = rows.get(cid)
        if not row:
            problems.append({"case_id": cid, "problem": "not in 02 A table"})
            continue
        fx = (assets.get(cid) or {}).get("fixture")
        orc = (assets.get(cid) or {}).get("oracle")
        if not fx or not orc:
            problems.append({"case_id": cid, "problem": "asset pair missing"})
            continue
        if not fx["sha256"].startswith(row["fixture_prefix"]):
            problems.append({"case_id": cid, "problem": "fixture prefix mismatch"})
        if not orc["sha256"].startswith(row["oracle_prefix"]):
            problems.append({"case_id": cid, "problem": "oracle prefix mismatch"})
        detail.append({
            "case_id": cid, "kind": row["kind"],
            "expected": row["expected"], "neg": row["neg"],
            "fixture": fx["path"], "fixture_sha256": fx["sha256"],
            "oracle": orc["path"], "oracle_sha256": orc["sha256"],
            "asset_copied": row["asset_copied"],
        })
    if problems:
        raise c.B0Error("ORACLE_DRIFT", c.canon(problems)[:400])
    if len(detail) != 9:
        raise c.B0Error("CASE_SET_INCOMPLETE", f"{len(detail)} != 9")

    text = "\n".join(
        ["# B0 case checklist (02 A baseline + 04 asset pins)", ""]
        + ["## " + d["case_id"] + " (" + d["kind"] + ")",
           "- expected: " + d["expected"],
           "- negative: " + d["neg"],
           "- fixture: " + d["fixture"] + " sha256:" + d["fixture_sha256"],
           "- oracle: " + d["oracle"] + " sha256:" + d["oracle_sha256"], ""]
        for d in detail
    ) + "\n"
    d = Path(out_dir)
    d.mkdir(parents=True, exist_ok=True)
    path = d / "b0_case_checklist.md"
    path.write_text(text, encoding="utf-8", newline="\n")
    if path.read_text(encoding="utf-8") != text:
        raise c.B0Error("CONSUMER_UNVERIFIED", "checklist readback")
    return c.receipt(
        "FHS5.PLP.B0.CaseChecklistReceipt@1",
        action="consume_b0_baseline",
        target="02_OVQP.A + 04.assets",
        manifest_sha256=got,
        cases=detail,
        case_count=len(detail),
        readback_path=str(path),
        readback_sha256=c.sha256_file(path),
        readback_verified=True,
        parsed_not_hashed_only=True,
        host="CODEX_NATIVE_LOCAL",
        timestamp=c.utc_now(),
    )


def w2_read(pack: str, scope: str, expect_sha: str) -> dict:
    try:
        v = g3pack.verify_pack(pack, expect_sha)
    except g3pack.PackError as exc:
        raise c.B0Error("SOURCE_INTEGRITY_FAILED", exc.token) from exc
    if not v["ok"]:
        raise c.B0Error("SOURCE_INTEGRITY_FAILED", ",".join(v["errors"]))
    p = v["pack"]
    ident = p.identity
    if scope != ident.get("scope"):
        raise c.B0Error("SCOPE_MISMATCH", f"{scope} != {ident.get('scope')}")
    wo = g3pack.select_work_order(
        p, project_id="FHS-5_PLP", subject_id="FHS-5_PLP/W2", scope="W2-NF-01",
        profile="GENERIC_CODEX_NATIVE_FIRST", wave="W2",
        operation_id="RUN-DELTA-01", case_id="W2-DELTA-01")
    case = p.case("W2-DELTA-01")
    frel = case["fixture"]
    fraw = c.read_bounded(c.resolve_inside(p.root, frel), frel)
    fx = c.strict_json(fraw, frel)
    if fx.get("effect") not in ("READ", "DRAFT"):
        raise c.B0Error("FALSE_AUTHORITY",
                        "selected row is not a READ/DRAFT action")
    never_sufficient = (fx.get("inputs") or {}).get("fixture_never_sufficient")
    if never_sufficient is not True:
        raise c.B0Error("DELTA_UNVERIFIED",
                        "fixture does not declare its own insufficiency")
    return c.receipt(
        "FHS5.PLP.W2.ReadReceipt@1",
        action="w2_minimal_read_select",
        target="W2-DELTA-01",
        subject=ident.get("subject_id"),
        scope=ident.get("scope"),
        scope_echo=ident.get("scope"),
        manifest_sha256=v["manifest_sha256"],
        selected_work_order=wo,
        selected_case={"case_id": case.get("case_id"), "fixture": case.get("fixture"),
                       "oracle": case.get("oracle"), "status": case.get("status")},
        used_fields={
            "case_id": fx.get("case_id"),
            "effect": fx.get("effect"),
            "child": fx.get("child"),
            "requirement_refs": fx.get("requirement_refs"),
            "fixture_sha256": c.sha256_bytes(fraw),
            "fixture_status": fx.get("status"),
            "fixture_never_sufficient": never_sufficient,
        },
        typed_missing=[
            {"item": "W2-05/W2-06 ISSUED grant", "state": "ABSENT"},
            {"item": "protected effect", "state": "NOT_ADMITTED"},
            {"item": "two independently produced nine-key periods",
             "state": "NOT_PRODUCED_IN_THIS_READ"},
        ],
        next_legal_action=("READ/DRAFT only; two independent nine-key periods "
                           "and an ISSUED grant are required before any W2 "
                           "effect; no PARK is claimed from fixture shapes"),
        effect_applied=False,
        writes="none",
        host="CODEX_NATIVE_LOCAL",
        timestamp=c.utc_now(),
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="B0 case consumer (C2/C8)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("checklist")
    a.add_argument("--b0-root", required=True)
    a.add_argument("--out-dir", required=True)
    a.add_argument("--expected-manifest-sha256")
    a.add_argument("--out")
    b = sub.add_parser("w2-read")
    b.add_argument("--pack", required=True)
    b.add_argument("--scope", default="W2-NF-01")
    b.add_argument("--expected-manifest-sha256", required=True)
    b.add_argument("--out")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "checklist":
            res = checklist(args.b0_root, args.out_dir, args.expected_manifest_sha256)
        else:
            res = w2_read(args.pack, args.scope, args.expected_manifest_sha256)
    except c.B0Error as exc:
        c.emit(exc.as_dict(), getattr(args, "out", None))
        return 2
    c.emit(res, getattr(args, "out", None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
