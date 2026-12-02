#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B0-BUILD-01 - G3 @2 consumer (C1 / C8).

The adopted G3 packs use ``FHS5.PLP.<W>.SourceManifest@2``; the historical
``w1_consumer`` refuses that schema.  This adapter reads the pack through
``g3pack`` (identity, file digests, assets, work orders) and emits the same
receipt semantics as ``w1_consumer``:

    subject / scope / action / target / used_fields /
    served(consumed) sha / readback path / readback_verified

It never writes to the pack and never claims a grant.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

import b0_common as c

c.bootstrap()

import g3pack  # noqa: E402

CASE_ROW_RE = re.compile(r"^\|\s*`(W1-[A-Z0-9]+-\d{2})`\s*\|(.+)\|\s*$")
SHA64_RE = re.compile(r"\b([0-9a-f]{64})\b")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _verified(pack: str, expect_sha: str | None) -> tuple[g3pack.Pack, dict]:
    try:
        v = g3pack.verify_pack(pack, expect_sha)
    except g3pack.PackError as exc:
        raise c.B0Error("SOURCE_INTEGRITY_FAILED", f"{exc.token}:{exc.detail}") from exc
    if not v["ok"]:
        raise c.B0Error("SOURCE_INTEGRITY_FAILED", ",".join(v["errors"]))
    return v["pack"], v


def _case_row(text: str, case_id: str) -> dict:
    for line in text.splitlines():
        m = CASE_ROW_RE.match(line.strip())
        if not m or m.group(1) != case_id:
            continue
        cells = [x.strip() for x in m.group(2).split("|")]
        if len(cells) < 6:
            continue
        shas = SHA64_RE.findall(line)
        if len(shas) < 2:
            continue
        return {
            "case_id": case_id,
            "kind": cells[0],
            "refs": cells[1],
            "pos": cells[2],
            "neg": cells[3],
            "fixture_sha256": shas[0],
            "oracle_sha256": shas[1],
        }
    raise c.B0Error("CLAUSE_NOT_FOUND", f"case row {case_id}")


def _asset(p: g3pack.Pack, rel: str) -> dict:
    a = p.asset(rel)
    if a is None:
        raise c.B0Error("ORACLE_DRIFT", f"asset not listed: {rel}")
    actual = p.root / rel
    if not actual.is_file():
        raise c.B0Error("ORACLE_DRIFT", f"asset missing: {rel}")
    info = {"path": rel, "bytes": actual.stat().st_size, "sha256": c.sha256_file(actual)}
    if info["bytes"] != a.get("bytes") or info["sha256"] != a.get("sha256"):
        raise c.B0Error("ORACLE_DRIFT", f"asset bytes drift: {rel}")
    return info


def _write_readback(out_dir: str, name: str, text: str) -> Path:
    d = Path(out_dir)
    d.mkdir(parents=True, exist_ok=True)
    p = d / name
    p.write_text(text, encoding="utf-8", newline="\n")
    back = p.read_text(encoding="utf-8")
    if back != text:
        raise c.B0Error("CONSUMER_UNVERIFIED", "readback mismatch")
    return p


def consume_case_checklist(pack: str, case_id: str, expect_sha: str | None,
                           out_dir: str, consumer_id: str) -> dict:
    p, v = _verified(pack, expect_sha)
    row = _case_row(p.text("03_W1_TQAEP.md"), case_id)
    order = p.man.get("pack_files") or []
    names = [f["path"] for f in order]
    if "03_W1_TQAEP.md" not in names:
        raise c.B0Error("PACK_INCOMPLETE_LOCAL", "03_W1_TQAEP.md not listed")
    fixture = _asset(p, f"assets/fixtures/{case_id}.json")
    oracle = _asset(p, f"assets/oracles/{case_id}.json")
    for kind, got, want in (("fixture", fixture["sha256"], row["fixture_sha256"]),
                            ("oracle", oracle["sha256"], row["oracle_sha256"])):
        if got != want:
            raise c.B0Error("ORACLE_DRIFT", f"{case_id}/{kind}")
    lines = [
        "# B0 bounded checklist: " + case_id,
        "",
        "- subject: " + str(p.identity.get("subject_id")),
        "- scope: " + str(p.identity.get("scope")),
        "- kind: " + row["kind"],
        "- requirement_refs: " + row["refs"],
        "- fixture_sha256: " + row["fixture_sha256"],
        "- oracle_sha256: " + row["oracle_sha256"],
        "",
        "## positive expectation",
        row["pos"],
        "",
        "## negative / first fail",
        row["neg"],
    ]
    text = "\n".join(lines) + "\n"
    target = f"consumed_{case_id}.md"
    path = _write_readback(out_dir, target, text)
    used = {
        "pack_file": "03_W1_TQAEP.md",
        "pack_file_sha256": p.file_sha("03_W1_TQAEP.md"),
        "fixture": fixture["path"],
        "fixture_sha256": fixture["sha256"],
        "oracle": oracle["path"],
        "oracle_sha256": oracle["sha256"],
        "case_row_kind": row["kind"],
    }
    return c.receipt(
        "FHS5.PLP.W1.Consumed@2",
        consumer_id=consumer_id,
        consumer_kind="b0-g3-consumer",
        subject=p.identity.get("subject_id"),
        scope=p.identity.get("scope"),
        scope_echo=p.identity.get("scope"),
        action="extract_case_checklist",
        target=case_id,
        used_fields=used,
        served_sha256=v["manifest_sha256"],
        consumed_sha256=sha256_bytes(text.encode("utf-8")),
        consumed_bytes=len(text.encode("utf-8")),
        readback_path=str(path),
        readback_sha256=c.sha256_file(path),
        readback_verified=True,
        parsed_not_hashed_only=True,
        source_schema=p.man.get("schema"),
        pack_tree_sha256=v["tree_sha256"],
        host="CODEX_NATIVE_LOCAL",
        timestamp=c.utc_now(),
    )


def consume_pack_summary(pack: str, expect_sha: str | None, out_dir: str,
                         consumer_id: str) -> dict:
    p, v = _verified(pack, expect_sha)
    ident = p.identity
    text = "\n".join([
        "# B0 pack summary",
        "",
        "- subject: " + str(ident.get("subject_id")),
        "- scope: " + str(ident.get("scope")),
        "- wave: " + str(ident.get("wave_id")),
        "- batch: " + str(ident.get("batch_id")),
        "- profile: " + str(ident.get("profile")),
        "- manifest_sha256: " + v["manifest_sha256"],
        "- pack_files: " + str(v["counts"]["files"]),
        "- assets: " + str(v["counts"]["assets"]),
        "- cases: " + str(v["counts"]["cases"]),
        "- work_orders: " + str(v["counts"]["work_orders"]),
        "- source_set_sha256: " + str(p.man.get("source_set_sha256")),
    ]) + "\n"
    path = _write_readback(out_dir, "consumed_pack_summary.md", text)
    return c.receipt(
        "FHS5.PLP.W1.Consumed@2",
        consumer_id=consumer_id,
        consumer_kind="b0-g3-consumer",
        subject=ident.get("subject_id"),
        scope=ident.get("scope"),
        scope_echo=ident.get("scope"),
        action="summarise_pack",
        target="pack",
        used_fields={"manifest_sha256": v["manifest_sha256"], "counts": v["counts"]},
        served_sha256=v["manifest_sha256"],
        consumed_sha256=sha256_bytes(text.encode("utf-8")),
        consumed_bytes=len(text.encode("utf-8")),
        readback_path=str(path),
        readback_sha256=c.sha256_file(path),
        readback_verified=True,
        parsed_not_hashed_only=True,
        source_schema=p.man.get("schema"),
        pack_tree_sha256=v["tree_sha256"],
        host="CODEX_NATIVE_LOCAL",
        timestamp=c.utc_now(),
    )


# ------------------------------------------------------------------ C1 / W0
W0_PINS = {
    "handoff": ("20b82d765425f9761437b14f562cc507d4d5ebb0456568d708351177d14e69c5", 3859),
    "p8": ("1b4bbcc96df5ecde55dcf5c8337b493fbf5fff13b09e053d83ab021dd2e2a63c", None),
    "checklist": ("96e66d6fd7901007cbdd8d7855a49a498a5bcf9e0fd58fb28f2c92242ab1d318", None),
    "consume": ("cc872413ef62dde438efdc382994af83645693099d9986b53902a287e6d7166a", None),
}


def _inside(root: Path, path: Path) -> bool:
    try:
        path.resolve(strict=True).relative_to(root)
        return True
    except ValueError:
        return False


def consume_w0(w0_root: str, handoff: str, p8: str, checklist: str, consume: str,
               scope: str, out_dir: str, consumer_id: str,
               expect: dict | None = None) -> dict:
    root = c.canonical_root(w0_root)
    paths = {"handoff": Path(handoff), "p8": Path(p8),
             "checklist": Path(checklist), "consume": Path(consume)}
    pins = dict(W0_PINS)
    for k, v in (expect or {}).items():
        if k in pins:
            pins[k] = (v, pins[k][1])
    if scope != "W0":
        raise c.B0Error("SCOPE_MISMATCH", f"{scope} != W0")
    for name, pth in paths.items():
        if not pth.is_file():
            raise c.B0Error("HANDOFF_INCOMPLETE", f"missing {name}")
        if not _inside(root, pth):
            raise c.B0Error("RECEIPT_LOCATOR_OUTSIDE", f"{name}: {pth}")
        want = pins[name][0]
        got = c.sha256_file(pth)
        if got != want:
            token = "PIN_MISMATCH_ORACLE" if name == "p8" else "RECEIPT_SHA_MISMATCH"
            raise c.B0Error(token, f"{name}: {got}")

    handoff_bytes = paths["handoff"].stat().st_size
    if pins["handoff"][1] and handoff_bytes != pins["handoff"][1]:
        raise c.B0Error("HANDOFF_INCOMPLETE", f"handoff bytes {handoff_bytes}")

    p8j, _ = c.load_json(paths["p8"], "P8")
    checks = p8j.get("checks")
    if not isinstance(checks, list) or len(checks) != 863:
        raise c.B0Error("PIN_MISMATCH_ORACLE", f"P8 checks {len(checks) if isinstance(checks, list) else checks}")
    if p8j.get("consumed") is not True or p8j.get("validation_ok") is not True:
        raise c.B0Error("HANDOFF_INCOMPLETE", "P8 not consumed/validated")

    cl, cl_raw = c.load_json(paths["checklist"], "checklist")
    items = cl.get("items") or []
    if len(items) != 44:
        raise c.B0Error("HANDOFF_INCOMPLETE", f"checklist items {len(items)}")
    for it in items:
        for key in ("case_id", "kind", "oracle_expectation", "w0_verdict"):
            if key not in it:
                raise c.B0Error("HANDOFF_INCOMPLETE", f"item missing {key}")
    cr, _ = c.load_json(paths["consume"], "consume")
    if cr.get("items") != 44 or cr.get("readback_ok") is not True:
        raise c.B0Error("HANDOFF_INCOMPLETE", f"consume items {cr.get('items')}")
    if cl.get("scope") != "FHS-5_PLP/W0":
        raise c.B0Error("SCOPE_MISMATCH", f"checklist scope {cl.get('scope')}")

    # real parse/use: re-derive one digest per item and read the bytes back
    ledger = []
    for it in items:
        atom = it.get("requirement_atom") or {}
        row = {
            "case_id": it["case_id"],
            "kind": it["kind"],
            "atom_sha256": c.canon_sha(atom),
            "verdict": it["w0_verdict"],
            "receipt": it.get("receipt"),
            "receipt_sha256": it.get("receipt_sha256"),
        }
        ledger.append(row)
    text = "\n".join(
        ["# B0 W0 consume readback", "",
         "- scope_echo: W0",
         "- handoff_bytes: " + str(handoff_bytes),
         "- p8_checks: " + str(len(checks)),
         "- checklist_items: " + str(len(items)),
         "- consume_readback_ok: true", ""]
        + ["| " + r["case_id"] + " | " + r["kind"] + " | " + r["verdict"] + " | "
           + r["atom_sha256"][:16] + " |" for r in ledger]
    ) + "\n"
    path = _write_readback(out_dir, "w0_consume_readback.md", text)
    if path.stat().st_size != len(text.encode("utf-8")):
        raise c.B0Error("CONSUMER_UNVERIFIED", "readback size mismatch")

    return c.receipt(
        "FHS5.PLP.W1.W0Consumed@2",
        consumer_id=consumer_id,
        consumer_kind="b0-g3-consumer",
        subject="FHS-5_PLP/W0",
        scope="W0",
        scope_echo="W0",
        action="consume_w0_handoff_p8_checklist",
        target="W0_HANDOFF.md",
        used_fields={
            "handoff_sha256": pins["handoff"][0],
            "handoff_bytes": handoff_bytes,
            "p8_sha256": pins["p8"][0],
            "p8_checks": len(checks),
            "p8_consumed": True,
            "p8_validation_ok": True,
            "checklist_sha256": pins["checklist"][0],
            "checklist_items": len(items),
            "consume_sha256": pins["consume"][0],
            "consume_items": 44,
            "consume_readback_ok": True,
        },
        item_ledger_sha256=c.canon_sha(ledger),
        item_ledger_count=len(ledger),
        served_sha256=pins["checklist"][0],
        consumed_sha256=sha256_bytes(text.encode("utf-8")),
        consumed_bytes=len(text.encode("utf-8")),
        readback_path=str(path),
        readback_sha256=c.sha256_file(path),
        readback_verified=True,
        parsed_not_hashed_only=True,
        source_schema=cl.get("schema"),
        host="CODEX_NATIVE_LOCAL",
        timestamp=c.utc_now(),
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="B0 G3 @2 consumer (C1/C8)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("case-checklist")
    a.add_argument("--pack", required=True)
    a.add_argument("--case", required=True)
    a.add_argument("--expected-manifest-sha256", required=True)
    a.add_argument("--out-dir", required=True)
    a.add_argument("--consumer-id", default=os.environ.get("COMPUTERNAME", "b0") + ":b0-consumer")
    a.add_argument("--out")

    b = sub.add_parser("pack-summary")
    b.add_argument("--pack", required=True)
    b.add_argument("--expected-manifest-sha256", required=True)
    b.add_argument("--out-dir", required=True)
    b.add_argument("--consumer-id", default="b0-consumer")
    b.add_argument("--out")

    d = sub.add_parser("w0-consume")
    d.add_argument("--w0-root", required=True)
    d.add_argument("--handoff", required=True)
    d.add_argument("--p8", required=True)
    d.add_argument("--checklist", required=True)
    d.add_argument("--consume", required=True)
    d.add_argument("--scope", default="W0")
    d.add_argument("--out-dir", required=True)
    d.add_argument("--consumer-id", default="b0-consumer")
    d.add_argument("--out")

    args = ap.parse_args(argv)
    try:
        if args.cmd == "case-checklist":
            res = consume_case_checklist(args.pack, args.case, args.expected_manifest_sha256,
                                         args.out_dir, args.consumer_id)
        elif args.cmd == "pack-summary":
            res = consume_pack_summary(args.pack, args.expected_manifest_sha256,
                                       args.out_dir, args.consumer_id)
        else:
            res = consume_w0(args.w0_root, args.handoff, args.p8, args.checklist,
                             args.consume, args.scope, args.out_dir, args.consumer_id)
    except c.B0Error as exc:
        c.emit(exc.as_dict(), args.out)
        return 2
    c.emit(res, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
