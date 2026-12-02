#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FHS-5 W1 B0 harness: Q1-Q8 execution against the adopted packs.

The harness writes every raw receipt under the B0 run root, measures
pre/post world hashes, and never promotes Current / LastGood / Release.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402

c.bootstrap()

import b0_case_consumer as cc  # noqa: E402
import b0_case_runner as runner  # noqa: E402
import b0_g3_bridge as bridge  # noqa: E402
import b0_g3_consumer as cons  # noqa: E402
import b0_guide_verifier as gv  # noqa: E402
import b0_b0mp_projection as proj  # noqa: E402
import b0_trace_projection as trace  # noqa: E402
import g3pack  # noqa: E402
import tpm_contracts_nf as tpm  # noqa: E402
import guide_nf  # noqa: E402

Z1_SHA = "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc"
Z2_SHA = "7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0"


def sh(cmd: list[str], cwd: str | None = None) -> dict:
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=60)
        return {"cmd": cmd, "exit": r.returncode, "stdout": r.stdout.strip(),
                "stderr": r.stderr.strip()}
    except Exception as exc:
        return {"cmd": cmd, "exit": None, "error": repr(exc)}


def attempt(fn, *a, **kw):
    try:
        return {"ok": True, "value": fn(*a, **kw)}
    except Exception as exc:  # noqa: BLE001 - uniform typed capture
        token = getattr(exc, "token", None) or type(exc).__name__
        detail = getattr(exc, "detail", None) or str(exc)
        return {"ok": False, "token": token, "detail": detail}


class H:
    def __init__(self, args):
        self.a = args
        self.run = Path(args.run_root)
        self.run.mkdir(parents=True, exist_ok=True)
        self.q = {}

    def dir(self, name: str) -> Path:
        d = self.run / name
        d.mkdir(parents=True, exist_ok=True)
        return d

    def save(self, name: str, obj) -> str:
        p = self.run / name
        c.write_json(p, obj)
        return str(p)

    # ------------------------------------------------------------ identity
    def identity(self) -> dict:
        rr = str(c.repo_root())
        head = sh(["git", "-C", rr, "rev-parse", "HEAD"])
        tree = sh(["git", "-C", rr, "rev-parse", "HEAD^{tree}"])
        branch = sh(["git", "-C", rr, "rev-parse", "--abbrev-ref", "HEAD"])
        status = sh(["git", "-C", rr, "status", "--porcelain=v2"])
        remote = sh(["git", "-C", rr, "remote", "-v"])
        who = sh(["whoami"])
        acl = sh(["icacls", rr])
        b0 = Path(self.a.b0_root)
        hashes = {}
        for n in ("00_ORSP_INDEX.md", "01_RECP.md", "02_OVQP.md",
                  "03_START_THIN_PROMPT.md", "04_SOURCE_MANIFEST.json"):
            p = b0 / n
            hashes[n] = {"bytes": p.stat().st_size, "sha256": c.sha256_file(p)}
        z1 = Path(self.a.z1)
        z2 = Path(self.a.z2)
        ident = c.receipt(
            "FHS5.PLP.B0.Identity@1",
            repo_root=rr,
            git={"head": head, "tree": tree, "branch": branch,
                 "status": status, "remote": remote},
            principal={"whoami": who, "acl": acl},
            platform={"python": sys.version, "os": platform.platform(),
                      "node": sh(["node", "--version"])},
            b0_files=hashes,
            z1={"root": str(z1), "manifest_sha256": c.sha256_file(z1 / "05_W1_SOURCE_MANIFEST.json")},
            z2={"root": str(z2), "manifest_sha256": c.sha256_file(z2 / "05_W2_SOURCE_MANIFEST.json")},
            expected={"z1": Z1_SHA, "z2": Z2_SHA},
            declared_gaps={
                "policy_epoch": "UNBOUND",
                "protected_effect_grant": "ABSENT",
                "distinct_checker_principal": "ABSENT",
                "host_seven_stage_served": "PARTIAL_LOCAL_ONLY",
            },
            acl_state="probed" if acl.get("exit") == 0 else "UNBOUND",
        )
        self.save("identity/identity.json", ident)
        return ident

    # ------------------------------------------------------------------ Q1
    def q1(self) -> dict:
        w = Path(self.a.w_root)
        w0 = w / "G3_20261127" / "runs" / "w0_close_20261127"
        out = self.dir("q1")
        pos = attempt(cons.consume_w0,
                      str(w0), str(w0 / "13/09_DELIVERY/W0_HANDOFF.md"),
                      str(w0 / "13/07_CONSUMER/runs/20261128T000245-5dc3792c/receipt.json"),
                      str(w0 / "w1_out_pos/w1_checklist.json"),
                      str(w0 / "w1_out_pos/consume_receipt.json"),
                      "W0", str(out / "w0"), "b0-q1-w0")
        cl = attempt(cons.consume_case_checklist, self.a.z1, "W1-API-01", Z1_SHA,
                     str(out / "z1"), "b0-q1-z1")
        neg = {}
        neg["wrong_pin"] = attempt(cons.consume_case_checklist, self.a.z1,
                                   "W1-API-01", "0" * 64, str(out / "neg1"), "b0-neg")
        neg["wrong_scope"] = attempt(cons.consume_w0,
                                     str(w0), str(w0 / "13/09_DELIVERY/W0_HANDOFF.md"),
                                     str(w0 / "13/07_CONSUMER/runs/20261128T000245-5dc3792c/receipt.json"),
                                     str(w0 / "w1_out_pos/w1_checklist.json"),
                                     str(w0 / "w1_out_pos/consume_receipt.json"),
                                     "W1", str(out / "neg2"), "b0-neg")
        neg["outside_locator"] = attempt(cons.consume_w0,
                                         str(w0), str(w0 / "13/09_DELIVERY/W0_HANDOFF.md"),
                                         str(Path(self.a.b0_root) / "04_SOURCE_MANIFEST.json"),
                                         str(w0 / "w1_out_pos/w1_checklist.json"),
                                         str(w0 / "w1_out_pos/consume_receipt.json"),
                                         "W0", str(out / "neg3"), "b0-neg")
        w0copy = out / "w0copy"
        (w0copy / "delivery").mkdir(parents=True, exist_ok=True)
        (w0copy / "consumer").mkdir(parents=True, exist_ok=True)
        (w0copy / "checklist").mkdir(parents=True, exist_ok=True)
        shutil.copy2(w0 / "13/09_DELIVERY/W0_HANDOFF.md", w0copy / "delivery/W0_HANDOFF.md")
        shutil.copy2(w0 / "w1_out_pos/w1_checklist.json", w0copy / "checklist/w1_checklist.json")
        shutil.copy2(w0 / "w1_out_pos/consume_receipt.json", w0copy / "checklist/consume_receipt.json")
        bad = w0copy / "consumer/receipt.json"
        raw = bytearray((w0 / "13/07_CONSUMER/runs/20261128T000245-5dc3792c/receipt.json").read_bytes())
        raw[-2] = raw[-2] ^ 0x01
        bad.write_bytes(bytes(raw))
        neg["p8_tamper"] = attempt(cons.consume_w0,
                                   str(w0copy), str(w0copy / "delivery/W0_HANDOFF.md"),
                                   str(bad),
                                   str(w0copy / "checklist/w1_checklist.json"),
                                   str(w0copy / "checklist/consume_receipt.json"),
                                   "W0", str(out / "neg4"), "b0-neg")
        res = c.receipt("FHS5.PLP.B0.Q1@1",
                        c1_w0=pos, z1_source_identity=cl, negatives=neg,
                        verdict=("PASS" if pos.get("ok") and cl.get("ok")
                                 and all(v.get("token") for v in neg.values()) else "PARTIAL"))
        self.save("q1/q1_result.json", res)
        return res

    # ------------------------------------------------------------------ Q2
    def q2(self) -> dict:
        out = self.dir("q2")
        ident1 = {"project_id": "FHS-5_PLP", "subject_id": "FHS-5_PLP/W1",
                  "scope": "W1-NF-01", "wave_id": "W1", "batch_id": "FHS-5/W1",
                  "work_id": self.a.work_id}
        ident2 = {"project_id": "FHS-5_PLP", "subject_id": "FHS-5_PLP/W2",
                  "scope": "W2-NF-01", "wave_id": "W2", "batch_id": "FHS-5/W2",
                  "work_id": self.a.work_id}
        contracts1 = tpm.build_contracts(self.a.z1, ident1)
        contracts2 = tpm.build_contracts(self.a.z2, ident2)
        review1 = tpm.review(contracts1, self.a.z1)
        review2 = tpm.review(contracts2, self.a.z2)
        self.save("q2/contracts_z1.json", contracts1)
        self.save("q2/contracts_z2.json", contracts2)
        self.save("q2/review_z1.json", review1)
        self.save("q2/review_z2.json", review2)

        injected = json.loads(json.dumps(contracts1))
        rows = injected["views"]["DEV"]["rows"]
        rows[0]["recovery"] = ""
        inj_review = tpm.review(injected, self.a.z1,
                                expected_subject_sha={"01_W1_DEV_ECP.md": "0" * 64})
        self.save("q2/review_injected.json", inj_review)
        findings = {f["id"] for f in inj_review["findings"]}

        tr = trace.build(self.a.z1, contracts1, self.a.work_id)
        self.save("q2/tracegraph.json", tr)
        res = c.receipt(
            "FHS5.PLP.B0.Q2@1",
            contracts={
                "z1": {"profile": contracts1["profile"],
                       "views": {k: {"count": (v or {}).get("count"),
                                     "ids": len((v or {}).get("ids") or [])}
                                 for k, v in contracts1["views"].items()},
                       "manifest_sha256": contracts1["manifest_sha256"]},
                "z2": {"profile": contracts2["profile"],
                       "views": {k: {"count": (v or {}).get("count"),
                                     "ids": len((v or {}).get("ids") or [])}
                                 for k, v in contracts2["views"].items()},
                       "manifest_sha256": contracts2["manifest_sha256"]},
            },
            review={"z1": {"checks": review1["checks"],
                           "findings": review1["finding_count"],
                           "wrote_bytes": review1["wrote_bytes"]},
                    "z2": {"checks": review2["checks"],
                           "findings": review2["finding_count"],
                           "wrote_bytes": review2["wrote_bytes"]}},
            injected_review={"findings": sorted(findings),
                             "has_missing_B": "R-002" in findings,
                             "has_subject_mutation": "R-009" in findings,
                             "wrote_bytes": inj_review["wrote_bytes"]},
            trace={"state": tr["state"], "nodes": tr["nodes_count"],
                   "edges": tr["edges_count"], "dangling": tr["dangling"]},
            verdict=("PASS" if review1["finding_count"] == 0
                     and review2["finding_count"] == 0
                     and review1["wrote_bytes"] == 0
                     and "R-002" in findings and "R-009" in findings
                     and tr["state"] == "TRACE_COMPLETE" else "PARTIAL"),
        )
        self.save("q2/q2_result.json", res)
        return res

    # ------------------------------------------------------------------ Q3
    def q3(self) -> dict:
        out = self.dir("q3")
        insp = bridge.inspect_package(self.a.z1, Z1_SHA)
        exp = bridge.explain_slice(self.a.z1, "all", None, Z1_SHA)
        sec = max(exp["sections"], key=lambda s: len(s["children"]) + len(s["negatives"]))
        clause = bridge.resolve_clause(self.a.z1, sec["path"], sec["heading"], Z1_SHA)
        ctx = bridge.render_agent_context(exp, "Codex", insp["scope"])
        cmp_self = bridge.compare_context(insp, insp)
        self.save("q3/inspect.json", insp)
        self.save("q3/explain.json", exp)
        self.save("q3/clause.json", clause)
        c.write_text(self.run / "q3" / "context.md", ctx["context_utf8"])
        self.save("q3/context.json", ctx)

        neg = {}
        for rel in ("..\\04", "../04_SOURCE_MANIFEST.json", "C:/Windows/win.ini",
                    "//server/share/x", "04_SOURCE_MANIFEST.json:ads",
                    "a\\b"):
            neg[rel] = attempt(bridge.probe_path, self.a.z1, rel)
        scratch = out / "scratch"
        scratch.mkdir(parents=True, exist_ok=True)
        outside = out / "outside_secret.txt"
        outside.write_text("canary\n", encoding="utf-8")
        outside_dir = out / "outside_dir"
        outside_dir.mkdir(parents=True, exist_ok=True)
        (outside_dir / "outside_secret.txt").write_text("canary\n", encoding="utf-8")
        link = scratch / "link.txt"
        try:
            if not link.exists():
                os.symlink(outside, link, target_is_directory=False)
            neg["symlink"] = attempt(bridge.probe_path, str(scratch), "link.txt")
        except OSError as exc:
            neg["symlink"] = {"ok": False, "token": "NOT_FORCED",
                              "detail": "OS refused link creation: " + str(exc)}
        jdir = scratch / "jlink"
        try:
            if not jdir.exists():
                r = subprocess.run(["cmd", "/c", "mklink", "/J", str(jdir),
                                    str(outside_dir)], capture_output=True, text=True)
                if r.returncode != 0:
                    raise OSError(r.stdout + r.stderr)
            neg["junction"] = attempt(bridge.probe_path, str(scratch), "jlink/outside_secret.txt")
        except OSError as exc:
            neg["junction"] = {"ok": False, "token": "NOT_FORCED",
                               "detail": "OS refused junction creation: " + str(exc)}
        (scratch / "dup.json").write_text('{"a":1,"a":2}', encoding="utf-8")
        (scratch / "nan.json").write_text('{"a":NaN}', encoding="utf-8")
        neg["dup_json"] = attempt(bridge.probe_json, str(scratch / "dup.json"))
        neg["nan_json"] = attempt(bridge.probe_json, str(scratch / "nan.json"))
        big = scratch / "big.txt"
        with open(big, "wb") as fh:
            fh.write(b"x" * (8 * 1024 * 1024 + 1))
        neg["oversize"] = attempt(bridge.probe_path, str(scratch), "big.txt")
        import body_resolver as br
        (scratch / "heading_only.md").write_text(
            "## Empty\n\n## Full\n\nreal body line\n", encoding="utf-8")
        neg["heading_only"] = attempt(bridge.probe_clause, str(scratch),
                                      "heading_only.md", "Empty")
        neg["unknown_heading"] = attempt(bridge.resolve_clause, self.a.z1,
                                         sec["path"], "no-such-heading-xyz", Z1_SHA)
        res = c.receipt(
            "FHS5.PLP.B0.Q3@1",
            inspect={k: insp.get(k) for k in
                     ("subject_id", "scope", "manifest_sha256", "counts",
                      "digest_domains", "read_only", "wrote_bytes")},
            explain={"sections": len(exp["sections"]),
                     "full_body_bytes": exp["full_body_bytes"],
                     "span_checked": exp["span_checked"]},
            clause={"path": clause["path"], "heading": clause["clause"]["heading"],
                    "line_start": clause["line_start"], "line_end": clause["line_end"],
                    "has_parent": clause["parent"] is not None,
                    "children": len(clause["children"]),
                    "negatives": len(clause["negatives"]),
                    "exceptions": len(clause["exceptions"]),
                    "span_matches": clause["span_matches_clause_text"]},
            context={"sha256": ctx["context_sha256"],
                     "bytes": len(ctx["context_utf8"].encode("utf-8")),
                     "untrusted_markers": ctx["untrusted_markers"]},
            compare_self=cmp_self["state"],
            negatives=neg,
            verdict=("PASS" if insp["wrote_bytes"] == 0
                     and clause["span_matches_clause_text"]
                     and len(clause["negatives"]) > 0
                     and all(v.get("token") for k, v in neg.items()
                             if k not in ("symlink", "junction")) else "PARTIAL"),
        )
        self.save("q3/q3_result.json", res)
        return res

    # ------------------------------------------------------------------ Q4
    def q4(self) -> dict:
        out = self.dir("q4")
        req = {"subject_id": "FHS-5_PLP/W1", "scope": "W1-NF-01",
               "target_host": "Codex", "requested_effect": "READ",
               "policy_epoch": "UNBOUND", "oracle_sha": None}
        pf = attempt(gv.guide_request, req, self.a.z1, "PACKAGE_FIRST", Z1_SHA)
        ca = attempt(gv.guide_request, req, self.a.z1, "CONTEXT_AUGMENTED", Z1_SHA)

        oracle_file = Path(self.a.b0_root) / "assets" / "oracles" / "W1-API-01.json"
        world = out / "world_raw.txt"
        world.write_text("b0 world raw v1\n", encoding="utf-8")
        repo_head = out / "repo_head.txt"
        repo_head.write_text(sh(["git", "-C", str(c.repo_root()), "rev-parse", "HEAD"]).get("stdout", ""),
                             encoding="utf-8")
        host_id = out / "host_id.json"
        c.write_json(host_id, {"host_id": "CODEX_NATIVE_LOCAL:" + os.environ.get("COMPUTERNAME", "unknown")})
        policy = out / "policy.json"
        c.write_json(policy, {"policy_epoch": "UNBOUND", "declared_gap": True})
        ctx = gv.make_context(Z1_SHA, "FHS-5_PLP/W1", "W1-NF-01",
                              str(c.repo_root()), str(repo_head), str(host_id),
                              str(policy), str(oracle_file), str(world), "NONE")
        c.write_json(out / "period_ctx.json", ctx)
        ev_a = out / "period_a_probe.json"
        c.write_json(ev_a, {"probe": "A", "pid": os.getpid(), "at": c.utc_now()})
        ev_b = out / "period_b_probe.json"
        c.write_json(ev_b, {"probe": "B", "pid": os.getpid(), "at": c.utc_now()})
        pa = gv.make_period(ctx, [str(ev_a)])
        pb = gv.make_period(ctx, [str(ev_b)])
        c.write_json(out / "period_a.json", pa)
        c.write_json(out / "period_b.json", pb)
        pair = gv.verify_pair(pa, pb, gv._original_verifier)
        self.save("q4/verified_pair.json", pair)

        world2 = out / "world_raw_variant.txt"
        world2.write_text("b0 world raw v2 (variant)\n", encoding="utf-8")
        ctx2 = gv.make_context(Z1_SHA, "FHS-5_PLP/W1", "W1-NF-01",
                               str(c.repo_root()), str(repo_head), str(host_id),
                               str(policy), str(oracle_file), str(world2), "NONE")
        ev_c = out / "period_c_probe.json"
        c.write_json(ev_c, {"probe": "C-variant", "pid": os.getpid(), "at": c.utc_now()})
        pc = gv.make_period(ctx2, [str(ev_c)])
        pair_variant = gv.verify_pair(pa, pc, gv._original_verifier)

        neg = {}
        neg["no_verifier"] = gv.verify_pair(pa, pb, None)
        neg["missing_period"] = gv.verify_pair(pa, {}, gv._original_verifier)
        p_caller = json.loads(json.dumps(pb))
        p_caller["ctx"]["caller_verified"] = True
        neg["caller_bool"] = gv.verify_pair(pa, p_caller, gv._original_verifier)
        p_missing = json.loads(json.dumps(pb))
        p_missing["ctx"]["world_raw_file"] = str(out / "does_not_exist.txt")
        neg["missing_key"] = gv.verify_pair(pa, p_missing, gv._original_verifier)
        p_foreign = json.loads(json.dumps(pb))
        p_foreign["ctx"]["scope"] = "W2-NF-01"
        neg["foreign_scope"] = gv.verify_pair(pa, p_foreign, gv._original_verifier)
        secret_try = attempt(guide_nf.render_thin_prompt,
                             {"identity": {"subject_id": "x", "scope": "W1-NF-01"}},
                             {"mode": "PACKAGE_FIRST", "advice": ["api_key: ghp_" + "a" * 24],
                              "scope_echo": "W1-NF-01"})
        req_bad = dict(req)
        req_bad["requested_effect"] = "HOST_EFFECT"
        neg["unknown_effect"] = attempt(gv.guide_request, req_bad, self.a.z1,
                                        "PACKAGE_FIRST", Z1_SHA)
        res = c.receipt(
            "FHS5.PLP.B0.Q4@1",
            modes={"PACKAGE_FIRST": pf, "CONTEXT_AUGMENTED": ca},
            verified_pair={"state": pair.get("state"),
                           "changed_keys": pair.get("changed_keys"),
                           "park_candidate": pair.get("park_candidate"),
                           "period_ids": pair.get("period_ids"),
                           "nine_keys_A": (pair.get("nine_keys") or {}).get("A"),
                           "nine_keys_B": (pair.get("nine_keys") or {}).get("B")},
            variant={"state": pair_variant.get("state"),
                     "changed_keys": pair_variant.get("changed_keys"),
                     "provenance": "SYNTHETIC_VARIANT_FOR_FALSIFICATION_NOT_A_MEASURED_DELTA"},
            negatives={k: {"token": (v.get("token") or (v.get("state") if isinstance(v, dict) else None)),
                           "detail": v.get("detail") if isinstance(v, dict) else None}
                       for k, v in neg.items()},
            secret_scan=secret_try,
            non_grant=all(((m.get("value") or {}).get("permission_state") == "NONE_GRANTED"
                           and (m.get("value") or {}).get("work_order_issued") is False)
                          for m in (pf, ca) if m.get("ok")),
            verdict=("PASS" if pf.get("ok") and ca.get("ok")
                     and pair.get("state") == "PARK_NO_DELTA"
                     and pair_variant.get("state") == "NEW_MATERIAL_EVIDENCE"
                     and all(v.get("state") == "DELTA_UNVERIFIED"
                             for k, v in neg.items()
                             if k in ("no_verifier", "missing_period", "caller_bool", "missing_key"))
                     else "PARTIAL"),
        )
        self.save("q4/q4_result.json", res)
        return res

    # ------------------------------------------------------------------ Q5
    def q5(self) -> dict:
        out = self.dir("q5")
        pr = attempt(proj.project, self.a.b0_root, str(out),
                     {"S": self.a.s_root, "R": self.a.r_root, "W": self.a.w_root},
                     self.a.b0_sha)
        par = attempt(proj.parity, self.a.z1, self.a.b0_root, str(out),
                      Z1_SHA, self.a.b0_sha)
        lastgood = g3pack.verify_pack(self.a.z1, Z1_SHA)
        readback = {
            "z1_manifest_sha256": lastgood["manifest_sha256"],
            "z1_tree_sha256": lastgood["tree_sha256"],
            "z1_ok": lastgood["ok"],
            "b0_04_sha256": c.sha256_file(Path(self.a.b0_root) / "04_SOURCE_MANIFEST.json"),
            "b0_04_unchanged": c.sha256_file(Path(self.a.b0_root) / "04_SOURCE_MANIFEST.json") == self.a.b0_sha,
        }
        self.save("q5/rollback_readback.json", readback)
        res = c.receipt(
            "FHS5.PLP.B0.Q5@1",
            projection=pr,
            parity={k: (par.get("value") or {}).get(k) for k in
                    ("state", "cases_compared", "failures", "b0_manifest_sha256")}
            if par.get("ok") else par,
            rollback=readback,
            abi_switched=False,
            verdict=("PASS" if pr.get("ok") and par.get("ok")
                     and (par.get("value") or {}).get("state") == "PARITY"
                     and readback["z1_ok"] and readback["b0_04_unchanged"] else "PARTIAL"),
        )
        self.save("q5/q5_result.json", res)
        return res

    # ------------------------------------------------------------------ Q6
    def q6(self) -> dict:
        stages = {
            "Selected": {"state": "OBSERVED", "evidence": "harness process launched"},
            "Loaded": {"state": "OBSERVED", "evidence": "python imported W1 impl modules"},
            "Installed": {"state": "NOT_OBSERVED", "evidence": "no host install performed"},
            "Bound": {"state": "NOT_OBSERVED", "evidence": "no host bind performed"},
            "Invoked": {"state": "OBSERVED", "evidence": "bridge/case tools invoked"},
            "ActualServed": {"state": "PARTIAL", "evidence": "rendered context bytes served to consumer"},
            "Consumed": {"state": "OBSERVED", "evidence": "fresh consumer readback (Q8)"},
        }
        res = c.receipt(
            "FHS5.PLP.B0.Q6@1",
            host="CODEX_NATIVE_LOCAL",
            stages=stages,
            other_hosts={"ChatGPT": "NOT_OBSERVED", "Hermes": "NOT_OBSERVED",
                         "FHS_3LM": "NOT_OBSERVED", "Legacy": "NOT_OBSERVED"},
            denominators={"host_cells_original": 21, "child_original": 9,
                          "actual_cells_this_run": 5,
                          "note": "21/9 not shrunk; this run covers only the CODEX slice"},
            negative_routes={"cross_host": "W1-HOST-02 (case runner)",
                             "skill_only": "W1-HOST-03 (case runner)"},
            verdict="PARTIAL_CODEX_SLICE_ONLY",
        )
        self.save("q6/q6_result.json", res)
        return res

    # ------------------------------------------------------------------ Q7
    def q7(self) -> dict:
        out = self.dir("q7")
        canary = out / "secret_canary.txt"
        canary.write_text("api_key: B0_CANARY_NOT_A_SECRET\n", encoding="utf-8")
        scan = attempt(guide_nf.render_thin_prompt,
                       {"identity": {"subject_id": "x", "scope": "W1-NF-01"}},
                       {"mode": "PACKAGE_FIRST",
                        "advice": ["token " + canary.read_text(encoding="utf-8").strip()],
                        "scope_echo": "W1-NF-01"})
        res = c.receipt(
            "FHS5.PLP.B0.Q7@1",
            path_containment="see Q3 negatives (PATH_OUTSIDE_ROOT)",
            secret_canary={"file": str(canary), "written": True,
                           "scan_result": scan,
                           "read_by_tool": False},
            off_on={"cold_off": "NOT_COVERED", "warm_on": "NOT_COVERED",
                    "reason": "no host install/bind in B0 scope; OPS effect not admitted"},
            sod={"principal": os.environ.get("USERNAME", "unknown"),
                 "maker": "author-self", "checker": "author-self",
                 "state": "AUTHOR_SELF_CHECK", "distinct_principal": False},
            recovery={"dev": "preimage / reverse patch defined",
                      "ops": "NOT_RUN", "unknown": "reconcile-before-retry"},
            forbidden_effects_measured_by="Q1-Q5 pre/post pack digests",
            verdict="PARTIAL_UNBOUND_SOD_AND_HOST",
        )
        self.save("q7/q7_result.json", res)
        return res

    # ------------------------------------------------------------------ Q8
    def q8(self) -> dict:
        out = self.dir("q8")
        fresh_dir = out / "fresh"
        cmd = [sys.executable, "-B", str(Path(__file__).resolve().parents[1] / "impl" / "b0_g3_consumer.py"),
               "case-checklist", "--pack", self.a.z1, "--case", "W1-API-01",
               "--expected-manifest-sha256", Z1_SHA, "--out-dir", str(fresh_dir),
               "--consumer-id", "fresh-pid-" + str(os.getpid()) + "-child",
               "--out", str(out / "fresh_receipt.json")]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        fresh = None
        if (out / "fresh_receipt.json").is_file():
            fresh = c.load_json(out / "fresh_receipt.json")[0]
            rb = Path(fresh["readback_path"])
            fresh["readback_rechecked"] = rb.is_file() and c.sha256_file(rb) == fresh["readback_sha256"]
        w2 = attempt(cc.w2_read, self.a.z2, "W2-NF-01", Z2_SHA)
        w2_neg = attempt(cc.w2_read, self.a.z2, "W1-NF-01", Z2_SHA)
        res = c.receipt(
            "FHS5.PLP.B0.Q8@1",
            fresh_consumer={"argv": cmd, "exit": r.returncode,
                            "stderr": r.stderr.strip(), "receipt": fresh},
            w2_read=w2, w2_wrong_scope=w2_neg,
            verdict=("PASS" if r.returncode == 0 and fresh
                     and fresh.get("readback_rechecked")
                     and w2.get("ok") and w2_neg.get("token") == "SCOPE_MISMATCH"
                     else "PARTIAL"),
        )
        self.save("q8/q8_result.json", res)
        return res

    def run_all(self) -> dict:
        ident = self.identity()
        pre = {"z1": c.digest_dir(self.a.z1), "z2": c.digest_dir(self.a.z2),
               "b0": c.digest_dir(self.a.b0_root)}
        self.q["Q1"] = self.q1()
        self.q["Q2"] = self.q2()
        self.q["Q3"] = self.q3()
        self.q["Q4"] = self.q4()
        self.q["Q5"] = self.q5()
        self.q["Q6"] = self.q6()
        self.q["Q7"] = self.q7()
        self.q["Q8"] = self.q8()
        self.q["cases"] = runner.run_all(self.a.b0_root, self.a.z1, self.a.z2,
                                         str(self.dir("cases")))
        post = {"z1": c.digest_dir(self.a.z1), "z2": c.digest_dir(self.a.z2),
                "b0": c.digest_dir(self.a.b0_root)}
        forbidden = sum(1 for k in pre if pre[k]["sha256"] != post[k]["sha256"])
        summary = c.receipt(
            "FHS5.PLP.B0.RunSummary@1",
            run_id=self.a.work_id,
            identity_file="identity/identity.json",
            results={k: v.get("verdict") for k, v in self.q.items() if isinstance(v, dict)},
            case_counts=(self.q.get("cases") or {}).get("counts"),
            prepost={"pre": pre, "post": post},
            forbidden_effect_count=forbidden,
            write_scope=str(self.run),
            claims={"w1_full_wave": False, "ph01_mvp": False, "checkpoint_a": False,
                    "w2_effect": False, "release": False, "independent": False},
        )
        self.save("results.json", summary)
        return summary


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="B0 harness Q1-Q8")
    ap.add_argument("--run-root", required=True)
    ap.add_argument("--b0-root", required=True)
    ap.add_argument("--b0-sha", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--z2", required=True)
    ap.add_argument("--s-root", required=True)
    ap.add_argument("--r-root", required=True)
    ap.add_argument("--w-root", required=True)
    ap.add_argument("--work-id", required=True)
    ap.add_argument("--out")
    args = ap.parse_args(argv)
    h = H(args)
    try:
        res = h.run_all()
    except Exception as exc:
        c.emit({"result": "ERROR", "error": repr(exc)}, args.out)
        raise
    c.emit(res, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
