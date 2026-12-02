#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B0-BUILD-03 - B0-MP 04 -> legacy-compatible projection (C5 / C8).

The B0-MP pack manifest (`...B0MP.SourceManifest@1`) is not accepted by any
current reader.  This adapter strict-reads it, re-verifies every member and
asset digest, and writes a *scratch* projection whose manifest uses the
generic profile schema understood by ``nf_reader.inspect_generic``:

    FHS5.PLP.B0MP.SourceManifest.NF@1

No original byte is modified; no ABI switch is performed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import b0_common as c

c.bootstrap()

import g3pack  # noqa: E402
import nf_reader  # noqa: E402

PROJ_SCHEMA = "FHS5.PLP.B0MP.SourceManifest.NF@1"
CASE_ROW = re.compile(r"^\|\s*`(W1-[A-Z0-9]+-\d{2})`\s*\|(.+)\|\s*$")
SHA64 = re.compile(r"\b([0-9a-f]{64})\b")
TOKEN = re.compile(r"`([A-Z][A-Z0-9_]{3,})`")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _verify_b0(b0_root: Path, expect: str | None) -> dict:
    man_path = b0_root / "04_SOURCE_MANIFEST.json"
    man, raw = c.load_json(man_path)
    got = sha256_bytes(raw)
    if expect and got != expect:
        raise c.B0Error("SOURCE_DIGEST_MISMATCH", f"04 {got}")
    for f in man.get("pack_files") or []:
        rel = f.get("path")
        p = c.resolve_inside(b0_root, rel)
        data = c.read_bounded(p, rel)
        if len(data) != f.get("bytes") or sha256_bytes(data) != f.get("sha256"):
            raise c.B0Error("SOURCE_DIGEST_MISMATCH", rel)
    for a in man.get("assets") or []:
        rel = a.get("path")
        p = c.resolve_inside(b0_root, rel)
        data = c.read_bounded(p, rel)
        if len(data) != a.get("bytes") or sha256_bytes(data) != a.get("sha256"):
            raise c.B0Error("SOURCE_DIGEST_MISMATCH", rel)
    return {"man": man, "sha256": got, "bytes": len(raw)}


def project(b0_root: str, out_dir: str, roots: dict | None = None,
            expect: str | None = None) -> dict:
    src = c.canonical_root(b0_root)
    ver = _verify_b0(src, expect)
    man = ver["man"]
    roots = roots or {}
    out = Path(out_dir)
    proj = out / "projection"
    if proj.exists():
        shutil.rmtree(proj)
    proj.mkdir(parents=True)

    pack_files = []
    for f in man.get("pack_files") or []:
        rel = f["path"]
        data = c.read_bounded(c.resolve_inside(src, rel), rel)
        dst = proj / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
        pack_files.append({"path": rel, "bytes": len(data),
                           "sha256": sha256_bytes(data)})

    sources = []
    for s in man.get("source_refs") or []:
        alias = s.get("label") or s.get("root")
        base = roots.get(alias) or (roots.get("S") if alias == "DL" else None)
        rel = s.get("path")
        if base and rel:
            abs_path = (Path(base) / rel).resolve()
        else:
            abs_path = Path(str(rel))
        if not abs_path.is_file() and base:
            # locators are recorded by file name under a root alias; resolve
            # the same name anywhere under that root and accept only an exact
            # digest match, otherwise keep LOCAL_MISSING_RECORDED.
            for cand in list(Path(base).rglob(Path(rel).name))[:64]:
                try:
                    if cand.is_file() and c.sha256_file(cand) == s.get("sha256"):
                        abs_path = cand.resolve()
                        break
                except OSError:
                    continue
        row = {"id": s.get("source_id", rel), "role": s.get("role"),
               "path": str(abs_path), "bytes": s.get("bytes"),
               "sha256": s.get("sha256")}
        if abs_path.is_file():
            actual = c.sha256_file(abs_path)
            if actual != s.get("sha256"):
                raise c.B0Error("SOURCE_DIGEST_MISMATCH", str(rel))
            row["availability"] = "LOCAL_VERIFIED"
        else:
            row["availability"] = "LOCAL_MISSING_RECORDED"
        sources.append(row)

    cases = []
    for a in man.get("assets") or []:
        cases.append({"case_id": a.get("case_id"), "role": a.get("role"),
                      "path": a.get("path"), "sha256": a.get("sha256")})

    gman = {
        "schema": PROJ_SCHEMA,
        "pack_version": "W1-B0MP-r2-projection",
        "candidate": "W1-B0MP-r2-projection",
        "project_id": man.get("project_id"),
        "subject_id": man.get("subject_id"),
        "scope": man.get("scope"),
        "wave_id": man.get("wave") or "W1",
        "batch_id": man.get("batch") or "B0",
        "profile": man.get("profile"),
        "claim_ceiling": "SHADOW_PROJECTION_ONLY_NOT_PRODUCT_ABI",
        "pack_files": pack_files,
        "sources": sources,
        "assets": cases,
        "manifest_self_hash": "EXTERNAL_RECORD_ONLY",
        "projection_of": {"path": "04_SOURCE_MANIFEST.json",
                          "sha256": ver["sha256"], "bytes": ver["bytes"]},
    }
    gpath = proj / "05_B0MP_SOURCE_MANIFEST.json"
    c.write_json(gpath, gman)

    insp = nf_reader.inspect_generic(str(proj))
    return c.receipt(
        "FHS5.PLP.B0.ProjectionReceipt@1",
        action="project_b0mp_04_to_generic_profile",
        target="04_SOURCE_MANIFEST.json",
        source_manifest_sha256=ver["sha256"],
        source_manifest_bytes=ver["bytes"],
        projection_root=str(proj),
        projection_manifest=str(gpath),
        projection_manifest_sha256=c.sha256_file(gpath),
        reader="nf_reader.inspect_generic",
        reader_state=insp.get("semantic_state"),
        reader_profile=insp.get("profile"),
        reader_identity=insp.get("identity"),
        reader_counts=insp.get("counts"),
        reader_pack_manifest_sha256=insp.get("pack_manifest_sha256"),
        reader_source_local_missing=insp.get("source_local_missing"),
        file_refs=insp.get("file_refs"),
        asset_count=len(cases),
        source_count=len(sources),
        abi_switched=False,
        writes="scratch_only",
        read_only_source=True,
    )


# ------------------------------------------------------------------- parity
def _old_case_rows(text: str) -> dict:
    out = {}
    for line in text.splitlines():
        m = CASE_ROW.match(line.strip())
        if not m:
            continue
        shas = SHA64.findall(line)
        if len(shas) < 2:
            continue
        cells = [x.strip() for x in m.group(2).split("|")]
        if len(cells) < 4:
            continue
        neg_tokens = TOKEN.findall(cells[3])
        out[m.group(1)] = {
            "kind": cells[0], "pos": cells[2], "neg": cells[3],
            "neg_token": neg_tokens[0] if neg_tokens else None,
            "fixture_sha256": shas[0], "oracle_sha256": shas[1],
        }
    return out


def _new_case_rows(text: str, assets: list[dict]) -> dict:
    full = {}
    for a in assets:
        full.setdefault(a.get("case_id"), {})[a.get("role")] = a
    out = {}
    for line in text.splitlines():
        m = CASE_ROW.match(line.strip())
        if not m:
            continue
        cells = [x.strip() for x in m.group(2).split("|")]
        if len(cells) < 6:
            continue
        cid = m.group(1)
        neg_tokens = TOKEN.findall(cells[1]) or TOKEN.findall(cells[2])
        fx = (full.get(cid) or {}).get("fixture") or {}
        orc = (full.get(cid) or {}).get("oracle") or {}
        out[cid] = {
            "kind": cells[0], "pos": cells[1], "neg": cells[2],
            "neg_token": neg_tokens[0] if neg_tokens else None,
            "fixture_prefix": cells[3].strip("`").rstrip("…"),
            "oracle_prefix": cells[4].strip("`").rstrip("…"),
            "fixture_sha256": fx.get("sha256"), "oracle_sha256": orc.get("sha256"),
        }
    return out


def parity(old_pack: str, b0_root: str, out_dir: str,
           expect_old: str | None = None, expect_b0: str | None = None) -> dict:
    old_root = c.canonical_root(old_pack)
    try:
        v = g3pack.verify_pack(str(old_root), expect_old)
    except g3pack.PackError as exc:
        raise c.B0Error("SOURCE_INTEGRITY_FAILED", exc.token) from exc
    if not v["ok"]:
        raise c.B0Error("SOURCE_INTEGRITY_FAILED", ",".join(v["errors"]))
    p = v["pack"]
    old_text = p.text("03_W1_TQAEP.md")
    old = _old_case_rows(old_text)

    b0 = c.canonical_root(b0_root)
    ver = _verify_b0(b0, expect_b0)
    man = ver["man"]
    ovqp = c.read_bounded(c.resolve_inside(b0, "02_OVQP.md"), "02_OVQP.md").decode("utf-8")
    new = _new_case_rows(ovqp, man.get("assets") or [])

    cases = sorted(cid for cid in (set(old) & set(new))
                   if new[cid].get("fixture_sha256") and new[cid].get("oracle_sha256"))
    deferred = sorted(cid for cid in (set(old) & set(new)) if cid not in cases)
    rows, failures = [], []
    for cid in cases:
        o, n = old[cid], new[cid]
        checks = [
            ("kind", o["kind"], n["kind"]),
            ("neg_token", o["neg_token"], n["neg_token"]),
            ("fixture_sha256", o["fixture_sha256"], n["fixture_sha256"]),
            ("oracle_sha256", o["oracle_sha256"], n["oracle_sha256"]),
        ]
        for field, a, b in checks:
            ok = a is not None and b is not None and str(a) == str(b)
            rows.append({"case_id": cid, "field": field, "old": a, "new": b,
                         "readback": ok, "loss": "NONE" if ok else "EXPLICIT_REVIEW"})
            if not ok:
                failures.append({"case_id": cid, "field": field, "old": a, "new": b})
        if n["fixture_prefix"] and n["fixture_sha256"] and \
                not n["fixture_sha256"].startswith(n["fixture_prefix"]):
            failures.append({"case_id": cid, "field": "fixture_prefix",
                             "old": n["fixture_prefix"], "new": n["fixture_sha256"]})
        if n["oracle_prefix"] and n["oracle_sha256"] and \
                not n["oracle_sha256"].startswith(n["oracle_prefix"]):
            failures.append({"case_id": cid, "field": "oracle_prefix",
                             "old": n["oracle_prefix"], "new": n["oracle_sha256"]})

    text = "\n".join(
        ["# B0 C5 parity crosswalk", "",
         "- old_pack_manifest_sha256: " + v["manifest_sha256"],
         "- b0_manifest_sha256: " + ver["sha256"],
         "- cases_compared: " + str(len(cases)),
         "- rows: " + str(len(rows)),
         "- failures: " + str(len(failures)), ""]
        + ["| " + r["case_id"] + " | " + r["field"] + " | " + r["loss"] + " |" for r in rows]
    ) + "\n"
    d = Path(out_dir)
    d.mkdir(parents=True, exist_ok=True)
    (d / "parity_crosswalk.md").write_text(text, encoding="utf-8", newline="\n")
    return c.receipt(
        "FHS5.PLP.B0.ParityReceipt@1",
        action="old_six_vs_b0_3plus2_shadow_parity",
        target="W1_13_cases_intersection",
        old_pack_manifest_sha256=v["manifest_sha256"],
        old_pack_tree_sha256=v["tree_sha256"],
        b0_manifest_sha256=ver["sha256"],
        cases_compared=cases,
        cases_deferred_not_copied=deferred,
        rows=rows,
        failures=failures,
        state="PARITY" if not failures else "EXPLICIT_REVIEW_REQUIRED",
        losses={},
        rollback_ref="LastGood: original pack bytes re-read; no Current change",
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="B0-MP projection (C5/C8)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("project")
    a.add_argument("--b0-root", required=True)
    a.add_argument("--out-dir", required=True)
    a.add_argument("--expected-manifest-sha256")
    a.add_argument("--s-root")
    a.add_argument("--r-root")
    a.add_argument("--w-root")
    a.add_argument("--out")
    b = sub.add_parser("parity")
    b.add_argument("--old-pack", required=True)
    b.add_argument("--b0-root", required=True)
    b.add_argument("--out-dir", required=True)
    b.add_argument("--expected-old-manifest-sha256")
    b.add_argument("--expected-b0-manifest-sha256")
    b.add_argument("--out")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "project":
            roots = {"S": args.s_root, "R": args.r_root, "W": args.w_root}
            res = project(args.b0_root, args.out_dir, roots,
                          args.expected_manifest_sha256)
        else:
            res = parity(args.old_pack, args.b0_root, args.out_dir,
                         args.expected_old_manifest_sha256,
                         args.expected_b0_manifest_sha256)
    except c.B0Error as exc:
        c.emit(exc.as_dict(), getattr(args, "out", None))
        return 2
    c.emit(res, getattr(args, "out", None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
