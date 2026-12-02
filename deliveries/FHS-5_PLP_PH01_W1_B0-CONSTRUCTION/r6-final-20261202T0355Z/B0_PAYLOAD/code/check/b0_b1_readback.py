#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B0 payload freeze and B1 set-algebra readback (v2).

Three commands:

    catalog : build the real R_required atom catalog from Z1/Z2/B0 and the
              67-row ECP ledger
    freeze  : hash every payload member (self-excluded)
    read    : fresh process verifies the manifest/members, then computes
              B1_minimum = (R_required - V_existing - V_B0) union I
              with explicit applicability, dedup and counter-tests

The readback never trusts a summary: it parses the same verified bytes it
hashes, rejects unknown schemas and wrong scope/namespace, and proves the
set algebra can move in both directions.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402

HOSTS = ["CODEX", "ChatGPT", "Hermes"]
STAGES = ["Selected", "Loaded", "Installed", "Bound", "Invoked",
          "ActualServed", "Consumed"]
W0_HOLDS = ["W0MP-H01", "W0MP-H02", "W0MP-H03", "W0MP-H08"]
W2_READ = ["W2-AUTH-01", "W2-DELTA-01"]

# Native adjudication of the 40 original-domain N/A ECP rows.  The original
# tag is not a B1 exclusion by itself: most are Native core controls.  Only
# rows whose obligation is explicitly another host/tooling are deferred.
NA_DEFER = {
    "OPS-POST-04": "OTHER_HOST_DEFER (Hermes 3 child rows)",
    "OPS-RB-01": "HOST_TOOLING_DEFER (container probe, not the Native CODEX entry)",
}


def sha(p) -> str:
    return c.sha256_file(p)


# ------------------------------------------------------------------ catalog
def build_catalog(z1: str, z2: str, b0_root: str, ecp_ledger: str) -> dict:
    z1 = c.canonical_root(z1)
    z2 = c.canonical_root(z2)
    b0 = c.canonical_root(b0_root)
    z1man, z1raw = c.load_json(z1 / "05_W1_SOURCE_MANIFEST.json")
    z2man, z2raw = c.load_json(z2 / "05_W2_SOURCE_MANIFEST.json")
    b0man, b0raw = c.load_json(b0 / "04_SOURCE_MANIFEST.json")
    ecp, ecpraw = c.load_json(ecp_ledger)
    rows = {r["id"]: r for r in ecp.get("rows") or []}
    atoms = []

    def add(aid, group, kind, predicate, applies=True, reason="", owner="",
            authority="", entry="", oracle="", extra=None, source="Z1",
            source_pin=""):
        atoms.append({
            "id": aid, "group": group, "kind": kind, "predicate": predicate,
            "subject": "FHS-5_PLP/W1", "scope": "W1-NF-01",
            "applies": applies, "applicability_reason": reason,
            "owner": owner, "authority": authority, "entry": entry,
            "oracle": oracle, "dedup_key": f"FHS-5_PLP/W1|{kind}|{predicate}|W1-NF-01",
            "source": source, "source_pin": source_pin,
            **(extra or {}),
        })

    z1_pin = sha(z1 / "05_W1_SOURCE_MANIFEST.json")
    z2_pin = sha(z2 / "05_W2_SOURCE_MANIFEST.json")
    b0_pin = sha(b0 / "04_SOURCE_MANIFEST.json")

    # 67 ECP: adjudicate every original-domain N/A row for Native.
    for rid, r in sorted(rows.items()):
        if r.get("original_domain") == "REQUIRED":
            applies, reason = True, "ORIGINAL_DOMAIN_REQUIRED"
        elif rid in NA_DEFER:
            applies, reason = False, NA_DEFER[rid]
        else:
            applies, reason = True, "NA_ORIGINAL_DOMAIN_ADJUDICATED_NATIVE_CORE_CONTROL"
        add(f"W1-ECP:{rid}", "B1-W1-ECP", "ECP", rid, applies, reason,
            "W1 Case Owner", "W1 full-wave grant",
            "W1/check/run_cases_nf.py",
            f"Z1 05 {z1_pin}",
            {"original_domain": r.get("original_domain"),
             "author_status": r.get("author_status"),
             "adjudication": "DEFER" if not applies else "NATIVE_REQUIRED"},
            source="Z1", source_pin=z1_pin)

    # 13 W1 cases
    for case in z1man.get("cases") or []:
        cid = case.get("case_id")
        add(f"W1-CASE:{cid}", "B1-W1-CASES", "CASE", cid, True, "",
            "W1 Case Owner", "Oracle realization freeze or original acceptance",
            "B0/impl/b0_case_runner.py", f"Z1 05 {z1_pin}",
            source="Z1", source_pin=z1_pin)

    # 21 host cells + 9 child
    for h in HOSTS:
        for st in STAGES:
            add(f"HOST:{h}:{st}", "B1-W1-HOST", "HOST", f"{h}/{st}", True, "",
                "Host Owner", "Host entry + served raw", "W1/impl/host_facade.py",
                "W1-HOST-01..03", source="Z1", source_pin=z1_pin)
    for i in range(1, 10):
        add(f"HOST-CHILD:{i:02d}", "B1-W1-HOST", "HOST_CHILD", f"child-{i:02d}",
            True, "", "Host Owner", "child raw", "W1/check/run_host_nf.py",
            "W1-HERMES-01", source="Z1", source_pin=z1_pin)

    add("W1-SOD:distinct-principal", "B1-W1-SOD", "SOD",
        "distinct Checker/Consumer principal", True, "", "Human Owner",
        "B0-U05", "B0/check/b0_harness.py", "02_OVQP §2.4",
        source="B0", source_pin=b0_pin)
    add("W1-PROJ:S5-switch", "B1-W1-PROJ", "PROJECTION",
        "3+2 shadow to canonical S5", True, "", "PLP Owner",
        "separate S5 adoption", "B0/impl/b0_b0mp_projection.py",
        "Z1 05 digest_contract", source="Z1", source_pin=z1_pin)

    for case in z2man.get("cases") or []:
        cid = case.get("case_id")
        read_only = cid in W2_READ
        add(f"W2-{'READ' if read_only else 'EFFECT'}:{cid}",
            "B1-W2-READ" if read_only else "B1-W2-EFFECT",
            "W2_READ" if read_only else "W2_EFFECT", cid, True, "",
            "W2 Owner" if read_only else "Original Issuer",
            "READ/DRAFT" if read_only else "W2-05/W2-06 ISSUED grant",
            "B0/impl/b0_case_consumer.py w2-read" if read_only else "W1/check/w2_receiver.py",
            f"Z2 05 {z2_pin}", source="Z2", source_pin=z2_pin)

    for h in W0_HOLDS:
        add(f"W0-HOLD:{h}", "B1-W0-HOLDS", "W0_HOLD", h, True, "",
            "W0 Case Owner", "W0 remediation", "G3_20261127 w0_close",
            "W0 P8 1b4bbcc9...", source="W0", source_pin="W0_P8_1b4bbcc9")

    for w in ("W3", "W4"):
        add(f"{w}:program", "B1-W34", "WAVE", w, True, "", "PLP Release Owner",
            f"{w} admission", "N/A", "N/A", source="NONE", source_pin="")

    groups = {}
    for a in atoms:
        groups.setdefault(a["group"], 0)
        groups[a["group"]] += 1
    return c.receipt(
        "FHS5.PLP.B0.B1Catalog@1",
        subject="FHS-5_PLP/W1", scope="W1-NF-01",
        atoms=atoms, atom_count=len(atoms),
        applicable_count=sum(1 for a in atoms if a["applies"]),
        groups=groups,
        sources={
            "z1_manifest_sha256": sha(z1 / "05_W1_SOURCE_MANIFEST.json"),
            "z2_manifest_sha256": sha(z2 / "05_W2_SOURCE_MANIFEST.json"),
            "b0_manifest_sha256": sha(b0 / "04_SOURCE_MANIFEST.json"),
            "ecp_ledger_sha256": sha(ecp_ledger),
        },
        notes=["catalog is evidence; read() verifies it as a payload member",
               "nine B1 groups are an index only, not the set"],
    )


# --------------------------------------------------------------- verification
def _verify_payload(root: Path, manifest_raw: bytes) -> tuple[dict, dict, dict]:
    man = c.strict_json(manifest_raw, "PAYLOAD_MANIFEST.json")
    if man.get("schema") != "FHS5.PLP.B0.PayloadManifest@1":
        raise c.B0Error("UNKNOWN_SCHEMA", str(man.get("schema")))
    members = man.get("members") or []
    if man.get("member_count") != len(members):
        raise c.B0Error("HANDOFF_INCOMPLETE", "member_count mismatch")
    paths = [m.get("path") for m in members]
    if len(paths) != len(set(paths)):
        raise c.B0Error("STRICT_JSON_REJECT", "duplicate member paths")
    by_path = {}
    for m in members:
        rel = m["path"]
        p = c.resolve_inside(root, rel)
        raw = c.read_bounded(p, rel)
        if len(raw) != m.get("bytes") or c.sha256_bytes(raw) != m.get("sha256"):
            raise c.B0Error("CONSUMER_UNVERIFIED", "digest " + rel)
        by_path[rel] = {"entry": m, "raw": raw, "path": p}
    rows = [f"{m['path']}|{m['bytes']}|{m['sha256']}" for m in members]
    if c.sha256_bytes("\n".join(rows).encode("utf-8")) != man.get("member_set_sha256"):
        raise c.B0Error("CONSUMER_UNVERIFIED", "member_set_sha256")
    return man, by_path, {"manifest_sha256": c.sha256_bytes(manifest_raw)}


def _pick(by_path: dict, names: list[str]) -> dict | None:
    for n in names:
        if n in by_path:
            return by_path[n]
    return None


def _claims(by_path: dict) -> dict:
    """Return V_B0 claims keyed by atom id, derived only from verified bytes."""
    claims = {}
    results = _pick(by_path, ["run/results.json", "results.json"])
    if not results:
        raise c.B0Error("HANDOFF_INCOMPLETE", "results.json missing")
    # same bytes hashed above are parsed here
    obj = c.strict_json(results["raw"], "results.json")
    schema = obj.get("schema")
    meta = {"results_schema": schema, "results_sha256":
            c.sha256_bytes(results["raw"]), "run_id": obj.get("run_id")}
    if schema == "FHS5.PLP.B0.RunSummary@1":
        verdicts = obj.get("results") or {}
        meta["verdicts"] = verdicts
    elif schema in ("FHS5.PLP.B0.TargetedSummary@1",
                    "FHS5.PLP.B0.TargetedSummary@2"):
        meta["verdicts"] = {"C6": (obj.get("c6") or {}).get("verdict"),
                            "C7": (obj.get("c7") or {}).get("verdict"),
                            "overall": obj.get("verdict")}
        meta["targeted"] = {"c6": obj.get("c6"), "c7": obj.get("c7"),
                            "case": obj.get("case_reconciliation"),
                            "ecp": obj.get("ecp_ledger")}
    else:
        raise c.B0Error("UNKNOWN_SCHEMA", str(schema))

    # case receipts: only PASS closes an original-case atom
    for rel, member in by_path.items():
        if not (rel.endswith(".json")
                and (rel.startswith("run/cases/") or rel.startswith("reuse_r2/cases/"))):
            continue
        rec = c.strict_json(member["raw"], rel)
        cid = rec.get("case_id")
        verdict = rec.get("verdict")
        if verdict == "PASS" and cid and str(cid).startswith("W1-"):
            claims[f"W1-CASE:{cid}"] = {"evidence": rel,
                                        "sha256": c.sha256_bytes(member["raw"]),
                                        "verdict": verdict}
        elif verdict == "REALIZATION_PASS" and cid:
            meta.setdefault("realizations", {})[cid] = rel
        if cid == "W2-AUTH-01" and verdict == "PASS":
            claims["W2-READ:W2-AUTH-01"] = {"evidence": rel,
                                           "sha256": c.sha256_bytes(member["raw"]),
                                           "verdict": verdict}

    # r3 C6 local seven stages
    c6 = (meta.get("targeted") or {}).get("c6") or {}
    if c6.get("verdict") == "PASS_LOCAL_ALL_SEVEN":
        for st in c6.get("stages") or []:
            claims[f"HOST:CODEX:{st}"] = {"evidence": "run/results.json#c6",
                                          "sha256": meta["results_sha256"],
                                          "verdict": c6["verdict"]}
    meta["reused_r2"] = None
    reuse = _pick(by_path, ["reuse_r2/results.json"])
    if reuse:
        robj = c.strict_json(reuse["raw"], "reuse_r2/results.json")
        if robj.get("schema") != "FHS5.PLP.B0.RunSummary@1":
            raise c.B0Error("UNKNOWN_SCHEMA", str(robj.get("schema")))
        meta["reused_r2"] = {"schema": robj["schema"],
                             "verdicts": robj.get("results"),
                             "case_counts": robj.get("case_counts"),
                             "sha256": c.sha256_bytes(reuse["raw"])}
    return {"claims": claims, "meta": meta}


# ------------------------------------------------------------------ set math
def _compute(catalog: dict, claims: dict, subject: str, scope: str,
             invalid: set | None = None) -> dict:
    if subject != catalog.get("subject") or scope != catalog.get("scope"):
        raise c.B0Error("SCOPE_MISMATCH", f"{subject}/{scope}")
    atoms = catalog.get("atoms") or []
    if not atoms:
        raise c.B0Error("HANDOFF_INCOMPLETE", "empty catalog")
    applicable = [a for a in atoms if a.get("applies")]
    v_b0 = set(claims)
    v_existing: set = set()  # nothing promoted without same-position raw pins
    I = set(invalid or ())
    remaining = [a for a in applicable
                 if a["id"] in I
                 or (a["id"] not in v_b0 and a["id"] not in v_existing)]
    dedup = {}
    for a in remaining:
        dedup.setdefault(a["dedup_key"], a)
    groups = {}
    for a in dedup.values():
        groups[a["group"]] = groups.get(a["group"], 0) + 1
    return {
        "applicable_count": len(applicable),
        "applicable_ids": [a["id"] for a in applicable],
        "v_existing": sorted(v_existing),
        "v_b0": sorted(v_b0),
        "I": sorted(I),
        "remaining": list(dedup.values()),
        "remaining_count": len(dedup),
        "groups": groups,
        "excluded_na": [{"id": a["id"], "reason": a["applicability_reason"]}
                        for a in atoms if not a.get("applies")],
    }


def _validate_claims(by_path: dict, claims: dict) -> None:
    for atom, claim in claims.items():
        ev = (claim or {}).get("evidence") or ""
        rel, _, frag = ev.partition("#")
        if not rel or rel not in by_path:
            raise c.B0Error("CLAIM_UNSUPPORTED", f"{atom}:{ev}")
        obj = c.strict_json(by_path[rel]["raw"], rel)
        if atom.startswith(("W1-CASE:", "W2-READ:")):
            want = atom.split(":", 1)[1]
            if obj.get("case_id") != want:
                raise c.B0Error("CLAIM_UNSUPPORTED", f"{atom}:case")
            if obj.get("verdict") != "PASS":
                raise c.B0Error("CLAIM_UNSUPPORTED", f"{atom}:verdict")
            if "expected_token" in obj and \
                    obj.get("observed_token") != obj["expected_token"]:
                raise c.B0Error("CLAIM_UNSUPPORTED", f"{atom}:token")
            if "expected_tokens" in obj and \
                    obj.get("observed_tokens") != obj["expected_tokens"]:
                raise c.B0Error("CLAIM_UNSUPPORTED", f"{atom}:tokens")
            if obj.get("effect_applied") is True:
                raise c.B0Error("CLAIM_UNSUPPORTED", f"{atom}:effect")
        elif atom.startswith("HOST:"):
            if frag != "c6":
                raise c.B0Error("CLAIM_UNSUPPORTED", f"{atom}:fragment")
            c6 = obj.get("c6") or {}
            stage = atom.rsplit(":", 1)[1]
            if c6.get("verdict") != "PASS_LOCAL_ALL_SEVEN" or \
                    stage not in (c6.get("stages") or []):
                raise c.B0Error("CLAIM_UNSUPPORTED", f"{atom}:stage")
        else:
            raise c.B0Error("CLAIM_UNSUPPORTED", f"{atom}:unknown-kind")


def _root_under(root: Path, allowed: list[Path]) -> bool:
    for a in allowed:
        try:
            root.relative_to(a)
            return True
        except ValueError:
            continue
    return False


def _invalidations(catalog: dict, z1: str | None, z2: str | None,
                   b0_root: str | None, w0_p8: str | None) -> dict:
    current = {}
    if z1:
        current["Z1"] = sha(os.path.join(z1, "05_W1_SOURCE_MANIFEST.json"))
    if z2:
        current["Z2"] = sha(os.path.join(z2, "05_W2_SOURCE_MANIFEST.json"))
    if b0_root:
        current["B0"] = sha(os.path.join(b0_root, "04_SOURCE_MANIFEST.json"))
    if w0_p8:
        current["W0"] = sha(w0_p8)
    invalid = set()
    changed = {}
    for a in catalog.get("atoms") or []:
        src = a.get("source")
        if src in current and a.get("source_pin") and \
                current[src] != a.get("source_pin"):
            invalid.add(a["id"])
            changed.setdefault(src, {"catalog": a["source_pin"], "current": current[src]})
    return {"I": invalid, "changed_sources": changed,
            "computed": bool(current)}


def _counter_tests(catalog: dict, claims: dict, comp: dict) -> list[dict]:
    out = []
    # 1. adding a valid predicate shrinks the set by exactly one
    if comp["remaining"]:
        victim = comp["remaining"][0]["id"]
        c2 = dict(claims)
        c2[victim] = {"evidence": "COUNTER_TEST_INJECTED", "sha256": "0" * 64,
                      "verdict": "PASS"}
        r2 = _compute(catalog, c2, catalog["subject"], catalog["scope"])
        out.append({"name": "add_valid_predicate", "atom": victim,
                    "before": comp["remaining_count"], "after": r2["remaining_count"],
                    "pass": r2["remaining_count"] == comp["remaining_count"] - 1
                    and victim not in {a["id"] for a in r2["remaining"]}})
    # 2. invalidating evidence restores the gap
    if comp["v_b0"]:
        victim = sorted(comp["v_b0"])[0]
        c3 = {k: v for k, v in claims.items() if k != victim}
        r3 = _compute(catalog, c3, catalog["subject"], catalog["scope"])
        out.append({"name": "invalidate_evidence", "atom": victim,
                    "before": comp["remaining_count"], "after": r3["remaining_count"],
                    "pass": r3["remaining_count"] == comp["remaining_count"] + 1
                    and victim in {a["id"] for a in r3["remaining"]}})
    # 3. empty evidence cannot close anything
    r4 = _compute(catalog, {}, catalog["subject"], catalog["scope"])
    out.append({"name": "empty_evidence", "before": comp["remaining_count"],
                "after": r4["remaining_count"],
                "pass": r4["remaining_count"] == comp["applicable_count"] > 0})
    # 4. wrong scope / namespace refused
    for name, subj, scope in (("wrong_scope", catalog["subject"], "W2-NF-01"),
                              ("wrong_namespace", "FHS-5_PLP/W2", catalog["scope"])):
        try:
            _compute(catalog, claims, subj, scope)
            out.append({"name": name, "pass": False, "error": "accepted"})
        except c.B0Error as exc:
            out.append({"name": name, "pass": exc.token == "SCOPE_MISMATCH",
                        "token": exc.token})
    # 5. a claim that points at no verified member is refused
    try:
        _validate_claims({}, {"X": {"evidence": "run/absent.json"}})
        out.append({"name": "false_claim", "pass": False, "error": "accepted"})
    except c.B0Error as exc:
        out.append({"name": "false_claim", "pass": exc.token == "CLAIM_UNSUPPORTED",
                    "token": exc.token})
    # 6. a non-empty invalidation set re-enters the remaining set
    if comp["v_b0"]:
        victim = sorted(comp["v_b0"])[0]
        r_i = _compute(catalog, claims, catalog["subject"], catalog["scope"],
                       invalid={victim})
        out.append({"name": "non_empty_I", "pass": victim in
                    {a["id"] for a in r_i["remaining"]}, "atom": victim})
    # 7. a root outside the allowed set is refused
    out.append({"name": "root_outside",
                "pass": not _root_under(Path("C:/outside"), [Path("C:/allowed")])})
    return out


# ---------------------------------------------------------------------- CLI
def freeze(payload_root: str, out_manifest: str | None = None) -> dict:
    root = c.canonical_root(payload_root)
    members = []
    for dirpath, dirnames, filenames in os.walk(root):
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
            "b0_version": c.B0_VERSION, "frozen_at": c.utc_now(),
            "root": str(root), "member_count": len(members),
            "members": members,
            "digest_rule": "sha256 over exact bytes; manifest excludes itself",
            "member_set_sha256": c.sha256_bytes(
                "\n".join(f"{m['path']}|{m['bytes']}|{m['sha256']}" for m in members)
                .encode("utf-8"))}
    target = Path(out_manifest) if out_manifest else root / "PAYLOAD_MANIFEST.json"
    c.write_json(target, body)
    return {**body, "manifest_path": str(target),
            "manifest_sha256": c.sha256_file(target)}


def read(payload_root: str, manifest: str | None = None,
         expect_manifest_sha: str | None = None,
         expect_subject: str | None = None,
         expect_scope: str | None = None,
         allowed_roots: list[str] | None = None,
         z1: str | None = None, z2: str | None = None,
         b0_root: str | None = None, w0_p8: str | None = None) -> dict:
    root = c.canonical_root(payload_root)
    mpath = Path(manifest) if manifest else root / "PAYLOAD_MANIFEST.json"
    raw_manifest = mpath.read_bytes()
    actual_manifest_sha = c.sha256_bytes(raw_manifest)
    if not expect_manifest_sha:
        raise c.B0Error("MANIFEST_PIN_REQUIRED",
                        "formal read needs an external exact pin")
    if actual_manifest_sha != expect_manifest_sha:
        raise c.B0Error("MANIFEST_PIN_MISMATCH",
                        f"{actual_manifest_sha} != {expect_manifest_sha}")
    roots = [c.canonical_root(p) for p in (allowed_roots or [])]
    if not roots:
        raise c.B0Error("ROOT_CONTAINMENT_REQUIRED",
                        "formal read needs an allowed root")
    if not _root_under(root, roots):
        raise c.B0Error("ROOT_OUTSIDE_ALLOWED", str(root))
    man, by_path, vmeta = _verify_payload(root, raw_manifest)
    cat_m = _pick(by_path, ["run/required_catalog.json", "required_catalog.json"])
    if not cat_m:
        raise c.B0Error("HANDOFF_INCOMPLETE", "required_catalog.json missing")
    catalog = c.strict_json(cat_m["raw"], "required_catalog.json")
    if catalog.get("schema") != "FHS5.PLP.B0.B1Catalog@1":
        raise c.B0Error("UNKNOWN_SCHEMA", str(catalog.get("schema")))
    if expect_subject and catalog.get("subject") != expect_subject:
        raise c.B0Error("SUBJECT_MISMATCH", catalog.get("subject"))
    if expect_scope and catalog.get("scope") != expect_scope:
        raise c.B0Error("SCOPE_MISMATCH", catalog.get("scope"))
    got = _claims(by_path)
    claims, meta = got["claims"], got["meta"]
    _validate_claims(by_path, claims)
    inv = _invalidations(catalog, z1, z2, b0_root, w0_p8)
    comp = _compute(catalog, claims, catalog["subject"], catalog["scope"],
                    invalid=inv["I"])
    tests = _counter_tests(catalog, claims, comp)
    return c.receipt(
        "FHS5.PLP.B1.Readback@2",
        action="fresh_b1_set_algebra_read",
        payload_root=str(root),
        payload_manifest_sha256=vmeta["manifest_sha256"],
        external_manifest_pin=expect_manifest_sha,
        root_containment="CHECKED",
        expected_subject=expect_subject, expected_scope=expect_scope,
        invalidations={"I": sorted(inv["I"]), "changed_sources":
                       inv["changed_sources"], "computed": inv["computed"]},
        member_count=man["member_count"],
        member_set_sha256=man["member_set_sha256"],
        verified=True,
        catalog_sha256=c.sha256_bytes(cat_m["raw"]),
        results_schema=meta["results_schema"],
        results_sha256=meta["results_sha256"],
        b0_run_id=meta.get("run_id"),
        b0_verdicts=meta.get("verdicts"),
        realizations=meta.get("realizations") or {},
        set_algebra={
            "formula": "B1_minimum=(R_required - V_existing - V_B0) union I",
            "R_required_total": catalog.get("atom_count"),
            "R_required_applicable": comp["applicable_count"],
            "reasoned_na": len(comp["excluded_na"]),
            "V_existing": comp["v_existing"],
            "V_B0_count": len(comp["v_b0"]),
            "V_B0": comp["v_b0"],
            "I": comp["I"],
            "remaining_count": comp["remaining_count"],
        },
        remaining_groups=comp["groups"],
        remaining_atoms=comp["remaining"],
        excluded_na=comp["excluded_na"],
        counter_tests=tests,
        readback_ok=all(t["pass"] for t in tests),
        host="CODEX_NATIVE_LOCAL_FRESH_PROCESS",
        timestamp=c.utc_now(),
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="B0 payload freeze / B1 set read")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("catalog")
    a.add_argument("--z1", required=True)
    a.add_argument("--z2", required=True)
    a.add_argument("--b0-root", required=True)
    a.add_argument("--ecp-ledger", required=True)
    a.add_argument("--out", required=True)
    b = sub.add_parser("freeze")
    b.add_argument("--payload-root", required=True)
    b.add_argument("--out-manifest")
    b.add_argument("--out")
    d = sub.add_parser("read")
    d.add_argument("--payload-root", required=True)
    d.add_argument("--manifest")
    d.add_argument("--expect-manifest-sha256", required=True)
    d.add_argument("--expect-subject", default="FHS-5_PLP/W1")
    d.add_argument("--expect-scope", default="W1-NF-01")
    d.add_argument("--allowed-root", action="append", default=[],
                   required=True)
    d.add_argument("--z1")
    d.add_argument("--z2")
    d.add_argument("--b0-root")
    d.add_argument("--w0-p8")
    d.add_argument("--out")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "catalog":
            res = build_catalog(args.z1, args.z2, args.b0_root, args.ecp_ledger)
            c.write_json(args.out, res)
            c.emit({"result": "OK", "catalog": args.out,
                    "atoms": res["atom_count"],
                    "applicable": res["applicable_count"],
                    "groups": res["groups"]}, None)
            return 0
        if args.cmd == "freeze":
            res = freeze(args.payload_root, args.out_manifest)
        else:
            res = read(args.payload_root, args.manifest,
                       args.expect_manifest_sha256, args.expect_subject,
                       args.expect_scope, args.allowed_root,
                       args.z1, args.z2, args.b0_root, args.w0_p8)
    except c.B0Error as exc:
        c.emit(exc.as_dict(), getattr(args, "out", None))
        return 2
    c.emit(res, getattr(args, "out", None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
