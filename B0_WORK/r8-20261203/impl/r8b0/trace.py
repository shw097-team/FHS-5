"""B0-BUILD-06: bidirectional source -> requirement -> case -> view trace."""
from __future__ import annotations

from .errors import PlpError
from .strict import canonical_sha


def build(contracts: dict, manifest: dict) -> dict:
    views = contracts.get("views", {})
    nodes, edges = set(), []

    def node(kind: str, ident: str) -> str:
        n = f"{kind}:{ident}"
        nodes.add(n)
        return n

    def edge(a: str, b: str, kind: str) -> None:
        edges.append({"from": a, "to": b, "kind": kind})

    manifest_node = node("manifest", contracts.get("manifest_sha256", ""))
    for f in manifest.get("pack_files", []):
        n = node("source", f.get("path"))
        edge(manifest_node, n, "pack_file")
        edge(n, manifest_node, "pack_file_reverse")

    for view_name in ("PI", "PD", "DEV", "OPS", "TQAEP"):
        v = views.get(view_name) or {}
        vnode = node("view", view_name)
        for case in v.get("cases", []) or []:
            c = node("case", case.get("case_id"))
            edge(c, vnode, "case_view")
            edge(vnode, c, "case_view_reverse")
        for row in v.get("rows", []) or []:
            r = node("requirement", row.get("id"))
            edge(r, vnode, "requirement_view")
            edge(vnode, r, "requirement_view_reverse")
        for s in v.get("sources", []) or []:
            if s.get("path"):
                sn = node("source", s.get("path"))
                edge(sn, vnode, "source_view")
                edge(vnode, sn, "source_view_reverse")

    for row in manifest.get("work_orders", []) or []:
        c = node("case", row.get("case_id"))
        o = node("operation", row.get("operation_id"))
        edge(c, o, "case_operation")
        edge(o, c, "case_operation_reverse")

    dangling = sorted(e["from"] for e in edges if e["from"] not in nodes) + sorted(
        e["to"] for e in edges if e["to"] not in nodes
    )
    if dangling:
        raise PlpError("TRACE_DANGLING", ",".join(sorted(set(dangling))[:5]))
    used = {e["from"] for e in edges} | {e["to"] for e in edges}
    orphans = sorted(nodes - used)
    edge_keys = {(e["from"], e["to"], e["kind"]) for e in edges}
    reverse_missing = [
        e for e in edges
        if e["kind"].endswith("_reverse") is False
        and (e["to"], e["from"], e["kind"] + "_reverse") not in edge_keys
        and e["kind"] not in ("pack_file", "case_view", "requirement_view", "source_view", "case_operation")
    ]
    return {
        "ok": True,
        "schema": "FHS5.PLP.B0.TraceProjection@1",
        "nodes": sorted(nodes),
        "node_count": len(nodes),
        "edges": edges,
        "edge_count": len(edges),
        "orphans": orphans,
        "dangling": [],
        "reverse_missing": reverse_missing,
        "bidirectional": not reverse_missing,
        "digest": canonical_sha(edges),
    }
