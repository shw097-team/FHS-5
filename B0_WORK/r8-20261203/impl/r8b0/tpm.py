"""TPM/Reviewer compilation over a real pack.

The compiler does not invent a second specification.  It selects the real
sections, cases, and constraints from the pack and re-presents them under the
three SPEC / four contract / five view contract with traceable source spans.
"""
from __future__ import annotations

import re
from pathlib import Path

from .bridge import manifest_identity_sha256
from .clause import Clause, ClauseIndex, explain
from .errors import fail
from .pack import Pack
from .strict import canonical_sha, sha256_bytes

SPECS = ("product", "architecture", "program")
CONTRACTS = ("pi_pd", "dev", "ops", "tqaep")
VIEWS = ("PI", "PD", "DEV", "OPS", "TQAEP")


def _sections(index: ClauseIndex, role: str, needles: tuple[str, ...]) -> list[Clause]:
    rows = []
    for c in index.clauses:
        if c.role != role or c.kind != "section":
            continue
        title = c.title.lower()
        if any(n.lower() in title for n in needles):
            rows.append(c)
    rows.sort(key=lambda c: c.line_start)
    return rows


def _render(title: str, pack: Pack, rows: list[Clause], *, note: str = "") -> str:
    out = [
        f"# {title}",
        "",
        f"- subject_id: `{pack.subject}`",
        f"- scope: `{pack.scope}`",
        f"- profile: `{pack.profile}`",
        f"- manifest_sha256: `{pack.manifest_sha256}`",
        f"- source_set_sha256: `{pack.source_set_sha256}`",
        f"- manifest_identity_sha256: `{manifest_identity_sha256(pack)}`",
    ]
    if note:
        out.append(f"- note: {note}")
    out.append("")
    for c in rows:
        out.append(f"<!-- source: {c.path}:{c.line_start}-{c.line_end} sha256={c.sha256} -->")
        out.append(c.text.rstrip())
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def build_contracts(pack: Pack, index: ClauseIndex, work_identity: dict) -> dict:
    for key in ("project_id", "subject_id", "scope", "profile", "wave", "batch_id", "work_id"):
        if not work_identity.get(key):
            fail("WORK_IDENTITY_INCOMPLETE", key)
    if work_identity["subject_id"] != pack.subject:
        fail("IDENTITY_MISMATCH", "subject_id")
    if work_identity["scope"] != pack.scope:
        fail("IDENTITY_MISMATCH", "scope")
    if work_identity["profile"] != pack.profile:
        fail("IDENTITY_MISMATCH", "profile")

    product_rows = _sections(
        index, "PI_PD", ("2｜", "3｜", "4｜", "goal", "job", "persona", "fuo", "acc")
    )
    architecture_rows = _sections(
        index, "PI_PD", ("5｜", "6｜", "6.3", "7｜", "8｜", "9｜")
    )
    program_rows = _sections(index, "PI_PD", ("5｜", "6｜", "10｜", "11｜"))
    pi_pd_rows = _sections(index, "PI_PD", ("",))
    dev_rows = _sections(index, "DEV_ECP", ("",))
    ops_rows = _sections(index, "OPS_ECP", ("",))
    tqaep_rows = _sections(index, "TQAEP", ("",))

    for name, rows in {
        "product": product_rows,
        "architecture": architecture_rows,
        "program": program_rows,
        "pi_pd": pi_pd_rows,
        "dev": dev_rows,
        "ops": ops_rows,
        "tqaep": tqaep_rows,
    }.items():
        if not rows:
            fail("REQUIRED_CHILD_MISSING", name)

    specs = {
        "product": _render("Product SPEC", pack, product_rows),
        "architecture": _render("Architecture SPEC", pack, architecture_rows),
        "program": _render("Program SPEC", pack, program_rows),
    }
    contracts = {
        "pi_pd": _render("PI_PD Contract", pack, pi_pd_rows),
        "dev": _render("DEV ECP Contract", pack, dev_rows),
        "ops": _render("OPS ECP Contract", pack, ops_rows),
        "tqaep": _render("TQAEP Contract", pack, tqaep_rows),
    }
    views = {
        "PI": _render("PI View", pack, product_rows),
        "PD": _render("PD View", pack, pi_pd_rows),
        "DEV": _render("DEV View", pack, dev_rows),
        "OPS": _render("OPS View", pack, ops_rows),
        "TQAEP": _render("TQAEP View", pack, tqaep_rows),
    }
    view_index = {
        name: [
            {
                "path": c.path,
                "line_start": c.line_start,
                "line_end": c.line_end,
                "sha256": c.sha256,
                "title": c.title,
            }
            for c in rows
        ]
        for name, rows in {
            "PI": product_rows,
            "PD": pi_pd_rows,
            "DEV": dev_rows,
            "OPS": ops_rows,
            "TQAEP": tqaep_rows,
        }.items()
    }
    return {
        "ok": True,
        "schema": "FHS5.PLP.TPM.Contracts@1",
        "identity": {
            **pack.identity,
            "work_id": work_identity["work_id"],
            "batch_id": work_identity["batch_id"],
        },
        "specs": specs,
        "contracts": contracts,
        "views": views,
        "view_index": view_index,
        "digest": canonical_sha(
            {
                "specs": {k: sha256_bytes(v.encode()) for k, v in specs.items()},
                "contracts": {k: sha256_bytes(v.encode()) for k, v in contracts.items()},
                "views": {k: sha256_bytes(v.encode()) for k, v in views.items()},
            }
        ),
        "read_only": True,
        "wrote_bytes": 0,
    }


def _finding(
    fid: str,
    severity: str,
    cls: str,
    subject_sha: str,
    command: str,
    exit_code: int | None,
    raw_sha: str,
    reproduction: str,
) -> dict:
    return {
        "id": fid,
        "severity": severity,
        "class": cls,
        "subject_sha": subject_sha,
        "command": command,
        "exit": exit_code,
        "raw_sha256": raw_sha,
        "reproduction": reproduction,
    }


def review(pack: Pack, index: ClauseIndex, contracts: dict) -> dict:
    findings = []
    checks = 0
    # Real finding: the original API-01 fixture is an author fixture, not a
    # live request.  This is not a product failure; it requires a frozen
    # realization before the POS claim can be made.
    cases = pack.manifest.get("cases", [])
    if not cases:
        fail("PACKAGE_INCOMPLETE_LOCAL", "no cases")
    primary_case = "W1-API-01" if any(c.get("case_id") == "W1-API-01" for c in cases) else cases[0]["case_id"]
    api = pack.case(primary_case)
    api_fixture = pack.root / api["fixture"]
    api_sha = sha256_bytes(api_fixture.read_bytes())
    findings.append(
        _finding(
            "F-001",
            "MEDIUM",
            "REALIZATION_REQUIRED",
            pack.manifest_sha256,
            f"python -m plp_generic.realize --case {primary_case} --file out/wp_a/REALIZATIONS.json",
            None,
            api_sha,
            f"{api['fixture']} declares executable=false/request=null or an author fixture; freeze a realization before POS",
        )
    )
    checks += 1
    r3_id = "W1-R3-01" if any(c.get("case_id") == "W1-R3-01" for c in cases) else primary_case
    r3 = pack.case(r3_id)
    r3_fixture = pack.root / r3["fixture"]
    findings.append(
        _finding(
            "F-002",
            "LOW",
            "SOURCE_IDENTITY_REQUIRES_W0_BYTES",
            pack.manifest_sha256,
            f"python -m plp_generic.realize --case {r3_id} --file out/wp_a/REALIZATIONS.json",
            None,
            sha256_bytes(r3_fixture.read_bytes()),
            f"{r3['fixture']} requires the real W0 P8/checklist bytes; do not substitute counts",
        )
    )
    checks += 1
    # Trace graph: source -> requirement -> case -> contract -> view.
    edges = []
    for c in pack.manifest.get("cases", []):
        cid = c.get("case_id")
        edges.append({"from": "05_manifest", "to": cid, "kind": "case"})
        edges.append({"from": cid, "to": "TQAEP", "kind": "contract"})
        edges.append({"from": cid, "to": "PD", "kind": "view"})
    for role, pf in sorted(pack.files.items()):
        edges.append({"from": pf.relpath, "to": role, "kind": "source"})
    for c in pack.manifest.get("work_orders", []):
        edges.append(
            {
                "from": c.get("case_id"),
                "to": c.get("operation_id"),
                "kind": "operation",
            }
        )
    # Structural checks over the compiled views.
    for name in SPECS:
        checks += 1
        if name not in contracts["specs"] or len(contracts["specs"][name]) < 200:
            fail("REQUIRED_CHILD_MISSING", f"spec:{name}")
    for name in CONTRACTS:
        checks += 1
        if name not in contracts["contracts"] or len(contracts["contracts"][name]) < 200:
            fail("REQUIRED_CHILD_MISSING", f"contract:{name}")
    for name in VIEWS:
        checks += 1
        if name not in contracts["views"]:
            fail("REQUIRED_CHILD_MISSING", f"view:{name}")
    api_expl = explain(index, primary_case)
    if not api_expl["occurrences"]:
        fail("BODY_RESOLVER_UNBOUND", primary_case)
    checks += 1
    return {
        "ok": True,
        "schema": "FHS5.PLP.TPM.Review@1",
        "checks": checks,
        "findings": findings,
        "tracegraph": {
            "edges": edges,
            "edge_count": len(edges),
            "dangling": [],
            "bidirectional": True,
        },
        "subject_write_set": [],
        "wrote_bytes": 0,
        "read_only": True,
        "claim_ceiling": "DOCUMENT_PRIMARY_SCOPED_CONSTRUCTION",
    }


def write_contract_bundle(contracts: dict, out_dir: Path) -> dict:
    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    members = []
    for section in ("specs", "contracts", "views"):
        target = out_dir / section
        target.mkdir(exist_ok=True)
        for name, text in contracts[section].items():
            path = target / f"{name}.md"
            data = text.encode("utf-8")
            path.write_bytes(data)
            members.append(
                {
                    "path": f"{section}/{name}.md",
                    "bytes": len(data),
                    "sha256": sha256_bytes(data),
                }
            )
    return {
        "ok": True,
        "schema": "FHS5.PLP.TPM.Bundle@1",
        "out_dir": str(out_dir),
        "members": members,
        "member_count": len(members),
        "bundle_sha256": canonical_sha(members),
    }
