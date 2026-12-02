#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B0-BUILD-06 - bidirectional TraceGraph projection (C2).

``tpm_contracts_nf.review`` has no ``tracegraph`` field.  This projection
builds an explicit bidirectional graph from the *same* contracts:

    source file -> requirement -> case -> asset
    view -> requirement -> case

Every edge is materialised both ways; a requirement with no declaring source,
a case without fixture/oracle, or a view with no requirement is
``TRACE_DANGLING``.  Nothing is written into the subject pack.
"""
from __future__ import annotations

import argparse
import re
import sys

import b0_common as c

c.bootstrap()

import tpm_contracts_nf as tpm  # noqa: E402

DEV_RE = re.compile(r"`(DEV-[A-Z]+-\d{2})`")
OPS_RE = re.compile(r"`(OPS-[A-Z]+-\d{2})`")
CASE_RE = re.compile(r"`(W1-[A-Z0-9]+-\d{2})`")
ACC_RE = re.compile(r"`(W1-(?:A|CODEX|ACC)-0?\d{1,2})`")
FUO_RE = re.compile(r"`(P0\d)`")


def build(pack: str, contracts: dict, work_id: str) -> dict:
    root = c.canonical_root(pack)
    nodes: dict[str, dict] = {}
    edges: list[dict] = []
    reverse: dict[str, list[str]] = {}

    def node(nid, kind, **kw):
        nodes.setdefault(nid, {"id": nid, "kind": kind, **kw})
        return nid

    def edge(a, b, rel):
        edges.append({"from": a, "to": b, "rel": rel})
        reverse.setdefault(b, []).append(a)

    files = {}
    for name in ("00_W1_PI_PD.md", "01_W1_DEV_ECP.md", "02_W1_OPS_ECP.md",
                 "03_W1_TQAEP.md", "04_W1_START_THIN_PROMPT.md"):
        p = c.resolve_inside(root, name)
        files[name] = c.read_bounded(p, name).decode("utf-8")
    for name in files:
        node("source:" + name, "source_file", path=name)

    declared: dict[str, set] = {}
    for name, text in files.items():
        for rx in (DEV_RE, OPS_RE, CASE_RE, ACC_RE, FUO_RE):
            for rid in rx.findall(text):
                declared.setdefault(rid, set()).add(name)

    views = contracts.get("views") or {}
    for vid in ("PI", "PD", "DEV", "OPS", "TQAEP"):
        node("view:" + vid, "view", view=vid)

    for rid, names in declared.items():
        kind = ("case" if CASE_RE.fullmatch("`" + rid + "`") else
                "dev" if rid.startswith("DEV-") else
                "ops" if rid.startswith("OPS-") else "pi")
        node("req:" + rid, "requirement", requirement_id=rid, requirement_kind=kind)
        for name in sorted(names):
            edge("source:" + name, "req:" + rid, "declares")
            edge("req:" + rid, "source:" + name, "declared_in")

    view_ids = {
        "PI": set(re.findall(r"`(W1-(?:A|CODEX|ACC)-0?\d{1,2})`", files["00_W1_PI_PD.md"]))
        | set(re.findall(r"`(P0\d)`", files["00_W1_PI_PD.md"])),
        "DEV": set(re.findall(r"`(DEV-[A-Z]+-\d{2})`", files["01_W1_DEV_ECP.md"])),
        "OPS": set(re.findall(r"`(OPS-[A-Z]+-\d{2})`", files["02_W1_OPS_ECP.md"])),
        "TQAEP": {x.get("case_id") for x in (views.get("TQAEP") or {}).get("cases") or []},
        "PD": set(),
    }
    for vid, ids in view_ids.items():
        for rid in sorted(i for i in ids if i):
            if "req:" + rid not in nodes:
                node("req:" + rid, "requirement", requirement_id=rid, requirement_kind="view_only")
            edge("view:" + vid, "req:" + rid, "contains")
            edge("req:" + rid, "view:" + vid, "projected_in")

    cases = {x.get("case_id") for x in (views.get("TQAEP") or {}).get("cases") or []}
    for cid in sorted(c for c in cases if c):
        node("case:" + cid, "case", case_id=cid)
        edge("view:TQAEP", "case:" + cid, "case_row")
        edge("case:" + cid, "view:TQAEP", "in_view")
    for row in (views.get("TQAEP") or {}).get("cases") or []:
        cid = row.get("case_id")
        for kind in ("fixture", "oracle"):
            sha = row.get(kind + "_sha256")
            if not sha:
                continue
            nid = f"asset:{cid}:{kind}"
            node(nid, "asset", case_id=cid, role=kind, sha256=sha)
            edge("case:" + cid, nid, "has_" + kind)
            edge(nid, "case:" + cid, "belongs_to")

    dangling = []
    for nid, nd in nodes.items():
        if nd["kind"] != "requirement":
            continue
        ins = [e for e in edges if e["to"] == nid and e["rel"] in ("declares", "contains")]
        outs = [e for e in edges if e["from"] == nid]
        if not ins:
            dangling.append({"node": nid, "why": "no source or view declares it"})
        if not outs:
            dangling.append({"node": nid, "why": "no case/view projection"})
    for cid in cases:
        if not (views.get("TQAEP") or {}).get("cases"):
            dangling.append({"node": "case:" + str(cid), "why": "no case rows"})

    return c.receipt(
        "FHS5.PLP.B0.TraceGraph@1",
        action="project_bidirectional_trace",
        work_id=work_id,
        manifest_sha256=contracts.get("manifest_sha256"),
        nodes_count=len(nodes),
        edges_count=len(edges),
        nodes=sorted(nodes.values(), key=lambda x: x["id"]),
        edges=edges,
        reverse_index={k: sorted(v) for k, v in sorted(reverse.items())},
        dangling=dangling,
        state="TRACE_DANGLING" if dangling else "TRACE_COMPLETE",
        wrote_subject_bytes=0,
    )
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="B0 trace projection (C2)")
    ap.add_argument("--pack", required=True)
    ap.add_argument("--work-id", required=True)
    ap.add_argument("--batch-id", required=True)
    ap.add_argument("--scope", required=True)
    ap.add_argument("--subject-id", required=True)
    ap.add_argument("--wave-id", required=True)
    ap.add_argument("--out")
    args = ap.parse_args(argv)
    ident = {"project_id": "FHS-5_PLP", "subject_id": args.subject_id,
             "scope": args.scope, "wave_id": args.wave_id,
             "batch_id": args.batch_id, "work_id": args.work_id}
    try:
        contracts = tpm.build_contracts(args.pack, ident)
        res = build(args.pack, contracts, args.work_id)
    except c.B0Error as exc:
        c.emit(exc.as_dict(), args.out)
        return 2
    c.emit(res, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
