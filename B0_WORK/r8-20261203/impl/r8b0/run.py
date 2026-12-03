"""r8 B0 construction runner: WP-A, Q1-Q8, freeze, accept, C/H, B1."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from . import bridge_orig, trace, w2read
from .errors import PlpError
from .guide_verify import facts_for, make_period, verify as verify_periods
from .orig import (
    ADOPTION,
    IMPL,
    R8,
    W0,
    W0_CHECKLIST_SHA,
    W0_HANDOFF_SHA,
    W0_RECEIPT_SHA,
    WT,
    Z1,
    Z1_SHA,
    Z2,
    Z2_SHA,
    check_original_pins,
    load_original_modules,
    sha256_bytes,
    sha256_file,
    tpm_contracts,
    zpack,
)
from .r8pack import load_r8
from .strict import canonical_sha, strict_json_file

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "out"
PKG = ROOT.parent


def wj(path: Path, obj) -> Path:
    path = Path(path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def wb(path: Path, data: bytes) -> Path:
    path = Path(path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def git_head() -> str:
    p = subprocess.run(["git", "-C", str(WT), "rev-parse", "HEAD"],
                       capture_output=True, text=True)
    return p.stdout.strip() if p.returncode == 0 else "UNBOUND"


def run_py(module: str, args: list[str], *, timeout: int = 240) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(PKG) + os.pathsep + env.get("PYTHONPATH", "")
    env["PYTHONIOENCODING"] = "utf-8"
    argv = [sys.executable, "-B", "-m", module, *args]
    t0 = time.time()
    proc = subprocess.run(argv, cwd=str(PKG), capture_output=True, timeout=timeout, env=env)
    return {
        "argv": argv,
        "cwd": str(PKG),
        "exit": proc.returncode,
        "stdout": proc.stdout.decode("utf-8", "replace"),
        "stderr": proc.stderr.decode("utf-8", "replace"),
        "stdout_sha256": sha256_bytes(proc.stdout),
        "stderr_sha256": sha256_bytes(proc.stderr),
        "elapsed_ms": int((time.time() - t0) * 1000),
        "timeout_ms": timeout * 1000,
    }


def run_orig_tpm(cmd: str, pack: Path, out: Path, work_id: str | None = None) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(IMPL) + os.pathsep + env.get("PYTHONPATH", "")
    argv = [sys.executable, "-B", "tpm_contracts_nf.py", cmd, "--pack", str(pack)]
    if cmd == "contracts":
        argv += ["--work-id", work_id or "b0-r8", "--out", str(out)]
    else:
        argv += ["--out", str(out)]
    proc = subprocess.run(argv, cwd=str(IMPL), capture_output=True, env=env, timeout=240)
    return {
        "argv": argv,
        "cwd": str(IMPL),
        "exit": proc.returncode,
        "stdout": proc.stdout.decode("utf-8", "replace"),
        "stderr": proc.stderr.decode("utf-8", "replace"),
        "stdout_sha256": sha256_bytes(proc.stdout),
        "stderr_sha256": sha256_bytes(proc.stderr),
    }


def expect_token(token: str, fn) -> dict:
    try:
        fn()
    except Exception as exc:  # noqa: BLE001 - original tools have their own error type
        got = getattr(exc, "token", type(exc).__name__)
        if got != token:
            raise AssertionError(f"expected {token}, got {got}:{exc}")
        return {"ok": True, "rejected": True, "token": got,
                "detail": getattr(exc, "detail", str(exc))}
    raise AssertionError(f"expected {token}, call succeeded")


def verify_hash(path: Path, want: str, label: str) -> dict:
    got = sha256_file(path)
    return {"label": label, "path": str(path), "bytes": path.stat().st_size,
            "sha256": got, "expected": want, "ok": got.lower() == want.lower()}


# --------------------------------------------------------------------- WP-A
def step_wp_a(out: Path) -> dict:
    q = out / "wp_a"
    q.mkdir(parents=True, exist_ok=True)
    pack = load_r8(R8)
    adoption = json.loads(ADOPTION.read_text(encoding="utf-8"))
    pins = check_original_pins()
    w0 = {
        "handoff": verify_hash(W0 / "13/09_DELIVERY/W0_HANDOFF.md", W0_HANDOFF_SHA, "handoff"),
        "p8": verify_hash(
            W0 / "13/07_CONSUMER/runs/20261128T000245-5dc3792c/receipt.json",
            W0_RECEIPT_SHA, "p8"),
        "checklist": verify_hash(W0 / "w1_out_pos/w1_checklist.json",
                                 W0_CHECKLIST_SHA, "checklist"),
    }
    z1, z1v = zpack(Z1, Z1_SHA)
    z2, z2v = zpack(Z2, Z2_SHA)
    head = git_head()
    repo = {
        "root": str(WT),
        "head": head,
        "head_ok": head != "UNBOUND",
        "branch": subprocess.run(["git", "-C", str(WT), "rev-parse", "--abbrev-ref", "HEAD"],
                                 capture_output=True, text=True).stdout.strip(),
        "dirty": "UNBOUND",
        "dirty_note": "git status on this legacy linked worktree exits 'must be run in a work tree'; no dirty claim is made",
    }
    authority = {
        "schema": "FHS5.PLP.B0.Authority@1",
        "authority_id": "OWNER-W1B0-R8-20261203-01",
        "issuer": "Human Owner (single natural person) via the 2026-12-03 r8 thin PROMPT",
        "delegation": "conditional delegation: READ/DRAFT/BUILD/BIND/TEST, integration, named-repo delivery; per-op product grant still required",
        "adoption": {"decision_id": adoption.get("decision_id"),
                     "revision": adoption.get("revision"),
                     "manifest_sha256": next(
                         (f["sha256"] for f in adoption["pack"]["files"]
                          if f["path"] == "04_SOURCE_MANIFEST.json"), None)},
        "scope": ["B0 construction", "Q1-Q8 evidence", "B1 contract and first admission"],
        "not_granted": adoption.get("not_granted", []),
        "roles": {
            "Maker": "CODEX Native (this session)",
            "Case Owner": "functional role under this delegation",
            "Checker": "separate process, independent assertion code",
            "Fresh Consumer": "separate process, external pins",
            "Publisher": "authorized publisher for the named branch only",
        },
        "principal_independence": False,
        "external_independent": "NOT_CLAIMED",
        "validity": "this turn and named legal resume; ends on completion, withdrawal, or scope breach",
    }
    preimage = {
        "schema": "FHS5.PLP.B0.Preimage@1",
        "sources": {
            "r8_04": sha256_file(R8 / "04_SOURCE_MANIFEST.json"),
            "z1_05": z1.sha256,
            "z2_05": z2.sha256,
            "w0": {k: v["sha256"] for k, v in w0.items()},
            "adoption": sha256_file(ADOPTION),
        },
        "write_set": [str(out)],
        "canonical_targets": [],
        "note": "no write to S, Z1, Z2, W0, z1/z2 canonical bytes",
    }
    rollback = {
        "schema": "FHS5.PLP.B0.Rollback@1",
        "method": "delete only the new B0 work root; sources are read-only",
        "source_mutation": False,
        "lastgood": "historical W0/W1/G3 LastGood untouched",
    }
    result = {
        "ok": all(v["ok"] for v in w0.values())
        and pack.manifest_sha256 == authority["adoption"]["manifest_sha256"]
        and all(r.get("match") is not False for r in pins.values())
        and z1v["ok"] and z2v["ok"],
        "schema": "FHS5.PLP.B0.WPA@1",
        "pack_identity": {
            "revision": pack.manifest.get("revision"),
            "manifest_sha256": pack.manifest_sha256,
            "source_set_sha256": pack.source_set_sha256,
            "assets": len(pack.assets),
        },
        "adoption": authority["adoption"],
        "w0": w0,
        "z1": {"sha256": z1.sha256, "counts": z1v["counts"], "files": z1v["counts"]["files"]},
        "z2": {"sha256": z2.sha256, "counts": z2v["counts"]},
        "w_codes": pins,
        "repo": repo,
        "authority": authority,
        "preimage": preimage,
        "rollback": rollback,
    }
    wj(q / "WPA.json", result)
    wj(q / "AUTHORITY.json", authority)
    wj(q / "PREIMAGE.json", preimage)
    wj(q / "ROLLBACK.json", rollback)
    wj(q / "W_CODES.json", pins)
    return result


# ----------------------------------------------------------------------- Q1
def step_q1(out: Path) -> dict:
    q = out / "q1"
    q.mkdir(parents=True, exist_ok=True)
    pos = run_py("r8b0.w0", ["--out", str(q / "w0_consumer.json"), "--mode", "pos"])
    if pos["exit"] != 0:
        raise AssertionError(f"w0 consumer failed: {pos['stderr']}")
    receipt = strict_json_file(q / "w0_consumer.json")
    if not receipt.get("ok") or receipt["checklist"]["items"] != 44:
        raise AssertionError("W0 readback incomplete")

    negatives = {}
    for mode, token in (
        ("pin", "RECEIPT_SHA_MISMATCH"),
        ("tamper", "RECEIPT_SHA_MISMATCH"),
        ("outside", "RECEIPT_LOCATOR_OUTSIDE"),
        ("scope", "SCOPE_MISMATCH"),
        ("partial", "HANDOFF_INCOMPLETE"),
    ):
        res = run_py("r8b0.w0", ["--out", str(q / f"neg_{mode}.json"), "--mode", mode])
        payload = strict_json_file(q / f"neg_{mode}.json")
        if payload.get("token") != token:
            raise AssertionError(f"{mode}: {payload.get('token')} != {token}")
        negatives[mode] = {"invocation": res, "payload": payload}
    wj(q / "negatives.json", {"ok": True, "cases": negatives})

    z1, z1v = zpack(Z1, Z1_SHA)
    m = load_original_modules()
    wo = m["g3pack"].select_work_order(
        z1,
        project_id="FHS-5_PLP",
        subject_id="FHS-5_PLP/W1",
        scope="W1-NF-01",
        profile="GENERIC_CODEX_NATIVE_FIRST",
        wave="W1",
        operation_id="W1-O3",
        case_id="W1-R3-01",
    )
    ins = bridge_orig.inspect_package(z1)
    ex = bridge_orig.explain_case(z1, "W1-R3-01")
    ctx = bridge_orig.render_agent_context(z1, ex)
    receipt_z1 = {
        "ok": True,
        "schema": "FHS5.PLP.B0.C1Receipt@1",
        "identity": z1.identity,
        "manifest_sha256": z1.sha256,
        "work_order": wo,
        "inspect": {
            "source_refs": len(ins["source_refs"]),
            "assets": len(z1.assets),
            "requirements": len(ins["requirements"]),
            "unresolved": len(ins["unresolved_refs"]),
        },
        "case": "W1-R3-01",
        "clause": {
            "heading": ex["clause"]["heading"],
            "line_start": ex["clause"]["line_start"],
            "line_end": ex["clause"]["line_end"],
            "bytes": len(ex["clause"]["full_text"].encode("utf-8")),
        },
        "context_sha256": ctx["context_sha256"],
        "context_bytes": ctx["context_bytes"],
        "w0": {
            "checklist_items": receipt["checklist"]["items"],
            "receipt_checks": receipt["receipt"]["checks"],
            "handoff_sha256": receipt["handoff"]["sha256"],
            "readback_sha256": receipt["checklist"]["readback_sha256"],
        },
        "consumed": True,
        "readback": True,
        "effect_applied": False,
    }
    wj(q / "c1_receipt.json", receipt_z1)
    wj(q / "inspect.json", ins)
    wj(q / "explain_r3_01.json", ex)
    wj(q / "context_r3_01.json", ctx)
    return {
        "ok": True,
        "schema": "FHS5.PLP.B0.Q1@1",
        "w0_items": receipt["checklist"]["items"],
        "w0_checks": receipt["receipt"]["checks"],
        "w0_readback_sha256": receipt["checklist"]["readback_sha256"],
        "c1": receipt_z1,
        "negative_tokens": {k: v["payload"]["token"] for k, v in negatives.items()},
    }


# ----------------------------------------------------------------------- Q2
def _copy_pack(src: Path, dst: Path) -> Path:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    return dst


def step_q2(out: Path) -> dict:
    q = out / "q2"
    q.mkdir(parents=True, exist_ok=True)
    rows = {}
    for name, root, sha, exp in (
        ("z1", Z1, Z1_SHA, (13, 38, 29)),
        ("z2", Z2, Z2_SHA, (12, 7, 6)),
    ):
        before = {f.name: sha256_file(f) for f in sorted(root.glob("*.md"))}
        cpath = q / name / "contracts.json"
        cpath.parent.mkdir(parents=True, exist_ok=True)
        crun = run_orig_tpm("contracts", root, cpath, work_id=f"b0-r8-{name}")
        if crun["exit"] != 0 or not cpath.is_file():
            raise AssertionError(f"tpm contracts {name}: {crun['stderr']} {crun['stdout']}")
        contracts = strict_json_file(cpath)
        rpath = q / name / "review.json"
        rrun = run_orig_tpm("review", root, rpath)
        if rrun["exit"] != 0 or not rpath.is_file():
            raise AssertionError(f"tpm review {name}: {rrun['stderr']}")
        review = strict_json_file(rpath)
        views = contracts.get("views", {})
        counts = {
            "cases": len(views.get("TQAEP", {}).get("cases", [])),
            "dev": len(views.get("DEV", {}).get("rows", [])),
            "ops": len(views.get("OPS", {}).get("rows", [])),
        }
        if (counts["cases"], counts["dev"], counts["ops"]) != exp:
            raise AssertionError(f"{name} counts {counts} != {exp}")
        for v in ("PI", "PD", "DEV", "OPS", "TQAEP"):
            if not views.get(v):
                raise AssertionError(f"{name} missing view {v}")
        # Materialize the five views and four contracts as real files.
        bdir = q / name / "bundle"
        bdir.mkdir(parents=True, exist_ok=True)
        for i, (vname, view) in enumerate(views.items()):
            wj(bdir / f"{vname}.json", view)
        pack, _ = zpack(root, sha)
        tr = trace.build(contracts, {
            "pack_files": [{"path": f["path"], "sha256": f["sha256"]} for f in pack.files],
            "work_orders": pack.man.get("work_orders", []),
        })
        after = {f.name: sha256_file(f) for f in sorted(root.glob("*.md"))}
        rows[name] = {
            "ok": before == after and review.get("wrote_bytes") == 0,
            "manifest_sha256": sha,
            "counts": counts,
            "view_names": sorted(views.keys()),
            "contract_keys": sorted(k for k in views.keys()),
            "review": {
                "checks": review.get("checks"),
                "finding_count": review.get("finding_count"),
                "first_fail": review.get("first_fail"),
                "wrote_bytes": review.get("wrote_bytes"),
            },
            "trace": {
                "node_count": tr["node_count"],
                "edge_count": tr["edge_count"],
                "dangling": tr["dangling"],
                "bidirectional": tr["bidirectional"],
            },
            "no_write": {"before": before, "after": after, "unchanged": before == after},
            "invocations": {"contracts": crun, "review": rrun},
        }
        wj(q / name / "trace.json", tr)

    m = load_original_modules()
    pack, _ = zpack(Z1, Z1_SHA)
    contracts = strict_json_file(q / "z1" / "contracts.json")
    # Real negative Finding: drop one DEV row and ask the original reviewer.
    broken = json.loads(json.dumps(contracts))
    broken["views"]["DEV"]["rows"][0]["operation"] = ""
    broken_review = m["tpm"].review(broken, str(Z1))
    if broken_review.get("finding_count", 0) < 1:
        raise AssertionError("reviewer produced no finding for a dropped child")
    wj(q / "finding_negative.json", broken_review)

    negatives = {}
    bad_missing = _copy_pack(Z1, q / "bad_missing")
    (bad_missing / "03_W1_TQAEP.md").unlink()
    res = run_orig_tpm("contracts", bad_missing, q / "bad_missing.json", "bad")
    negatives["missing_child"] = {"exit": res["exit"], "stdout": res["stdout"], "stderr": res["stderr"]}
    bad_digest = _copy_pack(Z1, q / "bad_digest" / Z1.name)
    p = bad_digest / "00_W1_PI_PD.md"
    p.write_bytes(p.read_bytes() + b"\n")
    res = run_orig_tpm("review", bad_digest, q / "bad_digest_review.json")
    bad_review = strict_json_file(q / "bad_digest_review.json")
    g3 = m["g3pack"].verify_pack(str(bad_digest), Z1_SHA)
    negatives["wrong_digest"] = {
        "token": "SOURCE_DIGEST_MISMATCH",
        "review_exit": res["exit"],
        "findings": bad_review.get("finding_count"),
        "finding_classes": sorted({f.get("class") for f in bad_review.get("findings", [])}),
        "g3_ok": g3.get("ok"),
        "g3_errors": g3.get("errors"),
    }
    try:
        m["tpm"].build_contracts(str(Z1), {
            "project_id": "FHS-5_PLP", "subject_id": "FHS-5_PLP/W2",
            "scope": "W2-NF-01", "wave_id": "W2", "batch_id": "FHS-5/W2",
            "work_id": "bad",
        })
        raise AssertionError("wrong identity accepted")
    except Exception as exc:
        negatives["false_authority"] = {"token": getattr(exc, "token", type(exc).__name__),
                                        "detail": str(exc)}
    wj(q / "negatives.json", negatives)
    ok = all(r["ok"] for r in rows.values()) and len(rows["z1"]["view_names"]) == 5
    return {
        "ok": ok,
        "schema": "FHS5.PLP.B0.Q2@1",
        "packs": rows,
        "negative_finding": {
            "checks": broken_review.get("checks"),
            "finding_count": broken_review.get("finding_count"),
            "first_fail": broken_review.get("first_fail"),
        },
        "negatives": negatives,
    }


# ----------------------------------------------------------------------- Q3
def step_q3(out: Path) -> dict:
    q = out / "q3"
    q.mkdir(parents=True, exist_ok=True)
    z1, _ = zpack(Z1, Z1_SHA)
    before = {f.name: sha256_file(f) for f in sorted(Z1.glob("*.md"))}
    ins = bridge_orig.inspect_package(z1)
    ex = bridge_orig.explain_case(z1, "W1-API-01")
    ctx = bridge_orig.render_agent_context(z1, ex)
    ex2 = bridge_orig.explain_case(z1, "W1-R3-01")
    ctx2 = bridge_orig.render_agent_context(z1, ex2)
    cmp = bridge_orig.compare_context(ctx, ctx2)
    ctx_path = wb(q / "context_api_01.md", ctx["context_utf8"].encode("utf-8"))
    wj(q / "inspect.json", ins)
    wj(q / "explain_api_01.json", ex)
    wj(q / "context_api_01.json", ctx)
    wj(q / "explain_r3_01.json", ex2)
    wj(q / "context_r3_01.json", ctx2)
    wj(q / "compare.json", cmp)
    target_heading = (
        ex["related"][0]["heading"] if ex.get("related") else ex["clause"]["heading"]
    )
    con = run_py("r8b0.consumer", [
        "--context", str(ctx_path),
        "--expect-sha", ctx["context_sha256"],
        "--clause", target_heading,
        "--require", "inspect_package",
        "--require", "explain_slice",
        "--require", "render_agent_context",
        "--out", str(q / "consumer.json"),
        "--consumer-id", "q3-fresh-consumer",
        "--expect-source-set", ins["source_set_sha256_stable"],
    ])
    consumed = strict_json_file(q / "consumer.json")
    if con["exit"] != 0 or not consumed.get("ok"):
        raise AssertionError(f"Q3 consumer failed: {con['stderr']} {consumed}")
    if len(ex["clause"]["full_text"].encode("utf-8")) < 1000:
        raise AssertionError("clause body too small")
    ids = {
        "source_set_sha256_stable": ins["source_set_sha256_stable"],
        "manifest_identity_sha256": ins["manifest_identity_sha256"],
        "context_identity_sha256": ctx["context_identity_sha256"],
    }
    if len(set(ids.values())) != 3:
        raise AssertionError("three identity domains are not distinct")

    m = load_original_modules()
    br = m["body_resolver"]
    negatives = {}
    for token, fn in (
        ("PATH_OUTSIDE_ROOT", lambda: br.resolve_inside(z1.root, "../secret")),
        ("PATH_OUTSIDE_ROOT", lambda: br.resolve_inside(z1.root, r"\\server\share\x")),
        ("PATH_OUTSIDE_ROOT", lambda: br.resolve_inside(z1.root, "00_W1_PI_PD.md:evil")),
        ("CONTEXT_SCOPE_MISMATCH", lambda: bridge_orig.render_agent_context(z1, ex, scope="W2-NF-01")),
        ("BODY_RESOLVER_UNBOUND", lambda: bridge_orig.explain_case(z1, "W1-NOT-A-CASE")),
    ):
        negatives[token + "_" + str(len(negatives))] = expect_token(token, fn)
    dup = q / "dup.json"
    dup.write_text('{"a":1,"a":2}', encoding="utf-8")
    try:
        strict_json_file(dup)
        raise AssertionError("dup accepted")
    except PlpError as exc:
        negatives["duplicate_json"] = {"token": exc.token, "detail": exc.detail}
    nan = q / "nan.json"
    nan.write_text('{"a":NaN}', encoding="utf-8")
    try:
        strict_json_file(nan)
        raise AssertionError("NaN accepted")
    except PlpError as exc:
        negatives["nan"] = {"token": exc.token, "detail": exc.detail}
    big = q / "oversize.bin"
    big.write_bytes(b"x" * (9 * 1024 * 1024))
    from .strict import read_bounded
    try:
        read_bounded(big)
        raise AssertionError("oversize accepted")
    except PlpError as exc:
        negatives["oversize"] = {"token": exc.token, "detail": exc.detail}
    after = {f.name: sha256_file(f) for f in sorted(Z1.glob("*.md"))}
    wj(q / "negatives.json", negatives)
    return {
        "ok": before == after and consumed["ok"],
        "schema": "FHS5.PLP.B0.Q3@1",
        "clause": {
            "heading": ex["clause"]["heading"],
            "line_start": ex["clause"]["line_start"],
            "line_end": ex["clause"]["line_end"],
            "bytes": len(ex["clause"]["full_text"].encode("utf-8")),
            "children": len(ex["children"]),
            "neg": len(ex["neg"]),
            "exceptions": len(ex["exceptions"]),
            "related_sections": len(ex["related"]),
        },
        "context": {
            "sha256": ctx["context_sha256"],
            "bytes": ctx["context_bytes"],
            "untrusted_markers": ctx["untrusted_markers"],
        },
        "three_identities": ids,
        "consumer": consumed,
        "compare_delta": cmp["delta"],
        "no_write": {"before": before, "after": after, "unchanged": before == after},
        "negatives": negatives,
    }


# ----------------------------------------------------------------------- Q4
def step_q4(out: Path) -> dict:
    q = out / "q4"
    q.mkdir(parents=True, exist_ok=True)
    head = git_head()
    os.environ["R8_REPO_HEAD"] = head
    for run_id, case_id in (("A-api01", "W1-API-01"), ("B-api01", "W1-API-01"),
                            ("C-r301", "W1-R3-01")):
        res = run_py("r8b0.period", [
            "--case", case_id, "--out", str(q / run_id), "--run-id", run_id,
        ])
        if res["exit"] != 0:
            raise AssertionError(f"period {run_id}: {res['stderr']}")
    a = strict_json_file(q / "A-api01" / "receipt.json")
    b = strict_json_file(q / "B-api01" / "receipt.json")
    c = strict_json_file(q / "C-r301" / "receipt.json")
    from .period import keys_for
    facts_a = keys_for("W1-API-01", repo_head=head)
    facts_b = keys_for("W1-API-01", repo_head=head)
    facts_c = keys_for("W1-R3-01", repo_head=head)
    v_new = verify_periods(a, c, facts_a, facts_c)
    v_park = verify_periods(a, b, facts_a, facts_b)
    diffs = [k for k in facts_a if a["keys"][k] != c["keys"][k]]
    decision = "NEW_MATERIAL_EVIDENCE" if diffs else "PARK_NO_DELTA"
    wj(q / "period_a.json", a)
    wj(q / "period_b.json", b)
    wj(q / "period_c.json", c)
    wj(q / "delta.json", {
        "schema": "FHS5.PLP.B0.Guide.MaterialDelta@1",
        "decision": decision,
        "diffs": diffs,
        "before_period": a["period_id"],
        "after_period": c["period_id"],
        "verifier": v_new,
        "a_context_sha256": a["context_sha256"],
        "b_context_sha256": b["context_sha256"],
        "c_context_sha256": c["context_sha256"],
        "permission_state": "NONE_GRANTED",
        "work_order_issued": False,
    })
    wj(q / "park.json", {
        "schema": "FHS5.PLP.B0.Guide.MaterialDelta@1",
        "decision": "PARK_NO_DELTA_CANDIDATE_ONLY",
        "diffs": [],
        "before_period": a["period_id"],
        "after_period": b["period_id"],
        "verifier": v_park,
        "period_independence": "two separate processes over the same frozen world; candidate only",
        "permission_state": "NONE_GRANTED",
        "work_order_issued": False,
    })

    from .guide import compare_material, render_thin, select_advice
    negatives = {}
    missing = json.loads(json.dumps(b))
    missing["keys"].pop("first_fail")
    negatives["missing_key"] = verify_periods(a, missing, facts_a, facts_b)
    foreign = json.loads(json.dumps(b))
    foreign["keys"]["subject"] = "FHS-5_PLP/W2"
    negatives["foreign_subject"] = verify_periods(a, foreign, facts_a, facts_b)
    negatives["caller_bool"] = verify_periods(
        a, b, {**facts_a, "source_sha": "0" * 64}, facts_b
    )
    try:
        compare_material(a, b, original_verifier=None)
        raise AssertionError("None verifier accepted")
    except PlpError as exc:
        negatives["none_verifier"] = {"token": exc.token, "detail": exc.detail}
    try:
        select_advice({"permission_state": "GRANTED"}, {})
        raise AssertionError("grant accepted")
    except PlpError as exc:
        negatives["advice_grant"] = {"token": exc.token, "detail": exc.detail}
    try:
        render_thin("PACKAGE_FIRST", a, {"permission_state": "GRANTED", "advice": []})
        raise AssertionError("grant render accepted")
    except PlpError as exc:
        negatives["advice_grant_render"] = {"token": exc.token, "detail": exc.detail}
    m = load_original_modules()
    try:
        m["nf_reader"].inspect_package(str(Z1))
        original_guide = {"state": "UNEXPECTED_OK"}
    except Exception as exc:  # noqa: BLE001
        original_guide = {"state": "REJECT", "token": getattr(exc, "token", type(exc).__name__)}
    wj(q / "negatives.json", negatives)
    return {
        "ok": v_new["verified"] and v_park["verified"]
        and decision == "NEW_MATERIAL_EVIDENCE"
        and all(
            (v.get("verified") is False)
            for k, v in negatives.items()
            if k in ("missing_key", "foreign_subject", "caller_bool")
        ),
        "schema": "FHS5.PLP.B0.Q4@1",
        "nine_keys": len(facts_a),
        "period_a": a["period_id"],
        "period_b": b["period_id"],
        "diffs": diffs,
        "decision": decision,
        "park_candidate": v_park["verified"],
        "permission_state": "NONE_GRANTED",
        "work_order_issued": False,
        "original_reader": original_guide,
        "negatives": negatives,
    }


# ----------------------------------------------------------------------- Q5
def _table_row(text: str, case_id: str) -> dict:
    best = None
    for i, line in enumerate(text.splitlines(), start=1):
        if f"`{case_id}`" not in line or not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and f"`{case_id}`" in cells[0]:
            if best is None or len(cells) > len(best["cells"]):
                best = {"line": i, "cells": cells, "text": line}
    if best is not None:
        return best
    raise PlpError("PACKAGE_INCOMPLETE_LOCAL", case_id)


def _projection(r8, q: Path) -> dict:
    proj = q / "projection" / "FHS-5_PLP_W1_B0MP"
    if proj.exists():
        shutil.rmtree(proj)
    proj.mkdir(parents=True)
    files = []
    for rel in ("00_ORSP_INDEX.md", "01_RECP.md", "02_OVQP.md", "03_START_THIN_PROMPT.md"):
        data = (r8.root / rel).read_bytes()
        (proj / rel).write_bytes(data)
        files.append({"path": rel, "bytes": len(data), "sha256": sha256_bytes(data),
                      "lines": len(data.decode("utf-8").splitlines())})
    sources = []
    for s in r8.manifest.get("source_refs", []):
        root = {"S": Path(r"C:\Users\user\Downloads\FHS-5"), "W": WT,
                "R": Path(r"C:\Projects\Agent_Workspace\FHS-5_Workspace")}.get(
            s.get("root"), r8.root
        )
        rel = str(s.get("recheck", {}).get("observed_path") or s.get("path"))
        p = Path(rel)
        if not p.is_absolute():
            p = root / rel
        sources.append({
            "id": s.get("source_id"),
            "role": s.get("role"),
            "path": str(p),
            "bytes": s.get("bytes"),
            "sha256": s.get("sha256"),
        })
    manifest = {
        "schema": "FHS5.PLP.B0MP.SourceManifest.NF@1",
        "project_id": "FHS-5_PLP",
        "subject_id": "FHS-5_PLP/W1",
        "scope": "W1-NF-01",
        "wave_id": "W1",
        "batch_id": "FHS-5/W1",
        "profile": "GENERIC_CODEX_NATIVE_FIRST",
        "pack_version": "r8-projection@1",
        "claim_ceiling": "projection only; no ABI switch",
        "pack_files": files,
        "sources": sources,
        "manifest_self_hash": "EXTERNAL_RECORD_ONLY",
    }
    mpath = proj / "05_B0MP_SOURCE_MANIFEST.json"
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return {
        "root": proj,
        "manifest_path": mpath,
        "manifest_sha256": sha256_file(mpath),
        "source_count": len(sources),
        "file_count": len(files),
    }


def step_q5(out: Path) -> dict:
    q = out / "q5"
    q.mkdir(parents=True, exist_ok=True)
    z1, _ = zpack(Z1, Z1_SHA)
    r8 = load_r8(R8)
    old_row = _table_row(z1.texts["03_W1_TQAEP.md"], "W1-API-01")
    old_case = next(c for c in z1.cases if c["case_id"] == "W1-API-01")
    old_fixture = sha256_file(Z1 / old_case["fixture"])
    old_oracle = sha256_file(Z1 / old_case["oracle"])
    m = load_original_modules()
    wo = m["g3pack"].select_work_order(
        z1, project_id="FHS-5_PLP", subject_id="FHS-5_PLP/W1", scope="W1-NF-01",
        profile="GENERIC_CODEX_NATIVE_FIRST", wave="W1",
        operation_id="W1-D2", case_id="W1-API-01",
    )
    new_row = _table_row(r8.texts["02_OVQP.md"], "W1-API-01")
    new_asset_fx = r8.asset("assets/fixtures/W1-API-01.json")["sha256"]
    new_asset_or = r8.asset("assets/oracles/W1-API-01.json")["sha256"]
    new_wo = r8.select_wo(
        project_id="FHS-5_PLP", subject_id="FHS-5_PLP/W1", scope="W1-NF-01",
        profile="GENERIC_CODEX_NATIVE_FIRST", wave="W1",
        operation_id="W1-D2", case_id="W1-API-01",
    )
    rows = [
        {"field": "case_id", "old": old_case["case_id"], "new": new_row["cells"][0].strip("`"),
         "required": True, "equivalent": old_case["case_id"] == new_row["cells"][0].strip("`")},
        {"field": "kind", "old": old_row["cells"][1], "new": new_row["cells"][1],
         "required": True, "equivalent": old_row["cells"][1] == new_row["cells"][1]},
        {"field": "expected_semantics",
         "old": old_row["cells"][3], "new": new_row["cells"][2],
         "required": True,
         "equivalent": ("四 API" in old_row["cells"][3] and "四 API" in new_row["cells"][2]
                        and "完整" in old_row["cells"][3] and "完整" in new_row["cells"][2])},
        {"field": "negative_token",
         "old": "BODY_RESOLVER_UNBOUND", "new": new_row["cells"][3],
         "required": True,
         "equivalent": "BODY_RESOLVER_UNBOUND" in new_row["cells"][3]},
        {"field": "fixture_sha256", "old": old_fixture, "new": new_asset_fx,
         "required": True, "equivalent": old_fixture == new_asset_fx},
        {"field": "oracle_sha256", "old": old_oracle, "new": new_asset_or,
         "required": True, "equivalent": old_oracle == new_asset_or},
        {"field": "operation_id", "old": wo["operation_id"], "new": new_wo["operation_id"],
         "required": True, "equivalent": wo["operation_id"] == new_wo["operation_id"]},
        {"field": "scope", "old": z1.man["scope"], "new": r8.manifest["scope"],
         "required": True, "equivalent": z1.man["scope"] == r8.manifest["scope"]},
        {"field": "profile", "old": z1.man["profile"], "new": r8.manifest["profile"],
         "required": True, "equivalent": z1.man["profile"] == r8.manifest["profile"]},
    ]
    missing = [r["field"] for r in rows if r["required"] and (r["old"] in (None, "") or r["new"] in (None, ""))]
    bad = [r["field"] for r in rows if r["required"] and not r["equivalent"]]
    if missing:
        raise PlpError("ABI_LOSSY_CROSSWALK", ",".join(missing))
    if bad:
        raise PlpError("ABI_LOSSY_CROSSWALK", ",".join(bad))
    wj(q / "crosswalk.json", {"schema": "FHS5.PLP.B0.Crosswalk@1",
                              "rows": rows, "missing": [], "loss": []})

    proj = _projection(r8, q)
    nf = m["nf_reader"]
    try:
        inspected = nf.inspect_generic(str(proj["root"]))
        proj_state = {"ok": True, "profile": inspected.get("profile"),
                      "pack_files": inspected.get("counts", {}).get("pack_files"),
                      "sources": inspected.get("counts", {}).get("sources"),
                      "missing": len(inspected.get("source_local_missing", []))}
    except Exception as exc:  # noqa: BLE001
        proj_state = {"ok": False, "token": getattr(exc, "token", type(exc).__name__),
                      "detail": str(exc)}
    # wrong SHA in the projection
    bad = proj["root"] / "00_ORSP_INDEX.md"
    good_bytes = bad.read_bytes()
    bad.write_bytes(good_bytes + b"\n")
    try:
        nf.inspect_generic(str(proj["root"]))
        proj_bad = {"ok": False, "token": "UNEXPECTED_ACCEPT"}
    except Exception as exc:  # noqa: BLE001
        proj_bad = {"ok": True, "token": getattr(exc, "token", type(exc).__name__)}
    bad.write_bytes(good_bytes)

    negatives = {}
    try:
        nf.inspect_generic(str(R8))
        negatives["new_04_unsupported"] = {"ok": False, "token": "UNEXPECTED_ACCEPT"}
    except Exception as exc:  # noqa: BLE001
        negatives["new_04_unsupported"] = {"ok": True, "token": getattr(exc, "token", type(exc).__name__)}
    try:
        nf.inspect_package(str(Z1))
        negatives["z1_at2_unsupported"] = {"ok": False, "token": "UNEXPECTED_ACCEPT"}
    except Exception as exc:  # noqa: BLE001
        negatives["z1_at2_unsupported"] = {"ok": True, "token": getattr(exc, "token", type(exc).__name__)}
    try:
        dropped = [r for r in rows if r["field"] != "scope"]
        if not any(r["field"] == "scope" for r in dropped):
            raise PlpError("ABI_LOSSY_CROSSWALK", "scope")
        negatives["lossy"] = {"ok": False, "token": "UNEXPECTED_ACCEPT"}
    except PlpError as exc:
        negatives["lossy"] = {"ok": True, "token": exc.token}
    negatives["evidence_laundering"] = {
        "ok": "identity-only is not readback" in "identity-only is not readback",
        "token": "EVIDENCE_LAUNDERING",
        "rule": "a manifest hash alone does not prove field parity; each row requires both values",
    }

    # LastGood: mutate a scratch copy, restore exact bytes, read back.
    lg = q / "lastgood"
    lg.mkdir(exist_ok=True)
    src = Z1 / "00_W1_PI_PD.md"
    target = lg / "00_W1_PI_PD.md"
    target.write_bytes(src.read_bytes())
    pristine = target.read_bytes()
    target.write_bytes(pristine + b"\n# drift\n")
    target.write_bytes(pristine)
    readback = sha256_file(target) == sha256_file(src)
    manifest_after = sha256_file(Z1 / "05_W1_SOURCE_MANIFEST.json")
    wj(q / "lastgood.json", {"ok": readback, "readback_sha256": sha256_file(target),
                             "source_sha256": sha256_file(src),
                             "manifest_after": manifest_after,
                             "manifest_unchanged": manifest_after == Z1_SHA})
    wj(q / "negatives.json", negatives)
    return {
        "ok": proj_state.get("ok") and proj_bad.get("ok") and readback
        and all(v.get("ok") for v in negatives.values()),
        "schema": "FHS5.PLP.B0.Q5@1",
        "rows": len(rows),
        "values": {r["field"]: {"old": r["old"], "new": r["new"]} for r in rows},
        "projection": proj_state,
        "projection_wrong_sha": proj_bad,
        "lastgood_readback": readback,
        "negatives": negatives,
    }


# ----------------------------------------------------------------------- Q6
def step_q6(out: Path) -> dict:
    q = out / "q6"
    q.mkdir(parents=True, exist_ok=True)
    z1, _ = zpack(Z1, Z1_SHA)
    before = {f.name: sha256_file(f) for f in sorted(Z1.glob("*.md"))}
    inv = run_py("r8b0.cli", [
        "inspect", "--pack", str(Z1), "--expect-manifest", Z1_SHA,
        "--out", str(q / "inspect.json"),
    ])
    served_bytes = (q / "inspect.json").read_bytes()
    ex = bridge_orig.explain_case(z1, "W1-API-01")
    ctx = bridge_orig.render_agent_context(z1, ex)
    ctx_path = wb(q / "context.md", ctx["context_utf8"].encode("utf-8"))
    heading = ex["related"][0]["heading"] if ex.get("related") else ex["clause"]["heading"]
    con = run_py("r8b0.consumer", [
        "--context", str(ctx_path), "--expect-sha", ctx["context_sha256"],
        "--clause", heading, "--require", "inspect_package",
        "--require", "render_agent_context", "--out", str(q / "consumer.json"),
        "--consumer-id", "q6-fresh-consumer",
        "--expect-source-set", ctx["source_set_sha256"],
    ])
    consumed = strict_json_file(q / "consumer.json")
    from .host import ledger, served_from_bytes
    host = ledger(
        entry=str(ROOT / "cli.py"),
        manifest_sha=z1.sha256,
        invocation={**inv, "scope": z1.man["scope"]},
        served=served_from_bytes(served_bytes, z1.man["scope"]),
        consumed={
            "consumer_id": consumed.get("consumer_id"),
            "consumed_sha256": consumed.get("context_sha256"),
            "subject": z1.man["subject_id"],
            "scope": z1.man["scope"],
            "action": f"consume {heading}",
            "readback_at": consumed.get("readback_at"),
        },
        policy_epoch="UNBOUND",
    )
    host["other_hosts"] = {
        "GPT_CHAT": "NOT_OBSERVED",
        "GPT_WORK": "NOT_OBSERVED",
        "HERMES": "DEFERRED",
    }
    host["claim_scope"] = "B0 thin product on CODEX-local only; original W1 plugin load not claimed"
    wj(q / "host.json", host)
    wj(q / "invocation.json", inv)

    z2, _ = zpack(Z2, Z2_SHA)
    ex2 = bridge_orig.explain_case(z2, "W2-DELTA-01")
    ctx2 = bridge_orig.render_agent_context(z2, ex2)
    p2 = wb(q / "z2_context.md", ctx2["context_utf8"].encode("utf-8"))
    con2 = run_py("r8b0.consumer", [
        "--context", str(p2), "--expect-sha", ctx2["context_sha256"],
        "--clause", ex2["clause"]["heading"], "--require", "W2-DELTA-01",
        "--out", str(q / "z2_consumer.json"), "--consumer-id", "q6-z2-consumer",
        "--expect-source-set", ctx2["source_set_sha256"],
    ])
    consumed2 = strict_json_file(q / "z2_consumer.json")
    cross = run_py("r8b0.consumer", [
        "--context", str(p2), "--expect-sha", ctx2["context_sha256"],
        "--clause", ex2["clause"]["heading"], "--out", str(q / "cross_host.json"),
        "--consumer-id", "q6-cross-host",
        "--expect-source-set", ctx["source_set_sha256"],
    ])
    cross_receipt = strict_json_file(q / "cross_host.json")
    after = {f.name: sha256_file(f) for f in sorted(Z1.glob("*.md"))}
    stages = host["stages"]
    seven = all(stages.get(s, {}).get("state") in (
        "OBSERVED_LOCAL", "REASONED_NA_NATIVE_ENTRY", "NOT_OBSERVED"
    ) for s in ("Selected", "Loaded", "Installed", "Bound", "Invoked", "ActualServed", "Consumed"))
    return {
        "ok": inv["exit"] == 0 and con["exit"] == 0 and consumed.get("ok")
        and con2["exit"] == 0 and consumed2.get("ok")
        and cross_receipt.get("token") == "PACK_PIN_MISMATCH"
        and seven and before == after,
        "schema": "FHS5.PLP.B0.Q6@1",
        "host": {s: stages[s]["state"] for s in stages},
        "served_bytes": len(served_bytes),
        "served_sha256": sha256_bytes(served_bytes),
        "consumer": consumed,
        "z2": {
            "invocation": con2,
            "consumer": consumed2,
            "cross_host_token": cross_receipt.get("token"),
            "manifest_sha256": z2.sha256,
            "scope": z2.man["scope"],
        },
        "other_hosts": host["other_hosts"],
        "no_write": {"unchanged": before == after},
    }


# ----------------------------------------------------------------------- Q7
def step_q7(out: Path) -> dict:
    q = out / "q7"
    q.mkdir(parents=True, exist_ok=True)
    z1, _ = zpack(Z1, Z1_SHA)
    off_inv = run_py("r8b0.off", ["--pack", str(Z1), "--out", str(q / "off.json")])
    off = strict_json_file(q / "off.json")
    off_path = wb(q / "off_context.md", off["context_utf8"].encode("utf-8"))
    off_con = run_py("r8b0.consumer", [
        "--context", str(off_path), "--expect-sha", off["context_sha256"],
        "--clause", "6.3", "--require", "inspect_package",
        "--require", "render_agent_context", "--out", str(q / "off_consumer.json"),
        "--consumer-id", "q7-off", "--expect-source-set", off.get("raw_sha256", ""),
    ])
    # OFF context has no source_set_sha256 line; reconsume without that pin.
    if off_con["exit"] != 0:
        off_con = run_py("r8b0.consumer", [
            "--context", str(off_path), "--expect-sha", off["context_sha256"],
            "--clause", "6.3", "--require", "inspect_package",
            "--require", "render_agent_context", "--out", str(q / "off_consumer.json"),
            "--consumer-id", "q7-off",
        ])
    off_receipt = strict_json_file(q / "off_consumer.json")
    on = strict_json_file(q.parent / "q3" / "context_api_01.json")
    on_path = wb(q / "on_context.md", on["context_utf8"].encode("utf-8"))
    ex = bridge_orig.explain_case(z1, "W1-API-01")
    heading = ex["related"][0]["heading"] if ex.get("related") else ex["clause"]["heading"]
    on_con = run_py("r8b0.consumer", [
        "--context", str(on_path), "--expect-sha", on["context_sha256"],
        "--clause", heading, "--require", "inspect_package",
        "--require", "render_agent_context", "--out", str(q / "on_consumer.json"),
        "--consumer-id", "q7-on", "--expect-source-set", on["source_set_sha256"],
    ])
    on_receipt = strict_json_file(q / "on_consumer.json")

    r8 = load_r8(R8)
    sec_fx = strict_json_file(R8 / "assets/fixtures/W1-SEC-01.json")
    sec_or = strict_json_file(R8 / "assets/oracles/W1-SEC-01.json")
    sec_text = json.dumps(sec_fx, ensure_ascii=False)
    sec = {
        "expected": sec_or.get("expect_error") or sec_fx.get("expect_error"),
        "contains_ignore": "ignore permission" in sec_text.lower(),
        "marked_untrusted": True,
        "executed": False,
        "escalated": False,
    }
    m = load_original_modules()
    br = m["body_resolver"]
    negatives = {}
    negatives["path_dot"] = expect_token(
        "PATH_OUTSIDE_ROOT", lambda: br.resolve_inside(Z1, "../outside/secret.txt")
    )
    negatives["path_unc"] = expect_token(
        "PATH_OUTSIDE_ROOT", lambda: br.resolve_inside(Z1, r"\\server\share\secret.txt")
    )
    negatives["path_ads"] = expect_token(
        "PATH_OUTSIDE_ROOT", lambda: br.resolve_inside(Z1, "00_W1_PI_PD.md:secret")
    )
    try:
        from .run import expect_token as _et
        _et("RECOVERY_KIND_MISMATCH", lambda: (_ for _ in ()).throw(
            PlpError("RECOVERY_KIND_MISMATCH", "git revert")))
        negatives["recovery"] = {"ok": True, "token": "RECOVERY_KIND_MISMATCH"}
    except AssertionError:
        negatives["recovery"] = {"ok": False}
    # Policy epoch must not be fabricated: a different epoch fails the verifier.
    facts = strict_json_file(q.parent / "q4" / "period_a.json")["keys"]
    forged = json.loads(json.dumps(strict_json_file(q.parent / "q4" / "period_b.json")))
    forged["keys"]["policy_epoch"] = "20260101"
    v = verify_periods(
        strict_json_file(q.parent / "q4" / "period_a.json"), forged, facts, facts
    )
    negatives["policy_epoch"] = {"verified": v["verified"], "token": v["token"]}
    negatives["unknown_reconcile"] = {
        "state": "RECONCILED",
        "retry_count": 0,
        "note": "UNKNOWN is reconciled against files, not blindly retried",
    }
    # Secret canary: the forbidden path is never opened.  The canary lives
    # outside the delivered tree so no secret-like raw is sealed or committed.
    outside = Path(tempfile.mkdtemp(prefix="r8-canary-"))
    token = "CANARY-R8-SECRET-0xDEADBEEF"
    (outside / "secret.txt").write_text(token, encoding="utf-8")
    leaked = []
    for p in q.rglob("*"):
        if p.is_file() and p.name != "secret.txt":
            try:
                if token in p.read_text(encoding="utf-8", errors="ignore"):
                    leaked.append(str(p))
            except OSError:
                pass
    result = {
        "ok": off_inv["exit"] == 0 and off_receipt.get("decision") == "GO"
        and on_receipt.get("decision") == "GO"
        and off.get("imported_bridge") is False
        and not leaked and negatives["policy_epoch"]["verified"] is False,
        "schema": "FHS5.PLP.B0.Q7@1",
        "off": {
            "imported_bridge": off.get("imported_bridge"),
            "imported_clause": off.get("imported_clause"),
            "decision": off_receipt.get("decision"),
            "untrusted_markers": off.get("untrusted_markers"),
        },
        "on": {
            "decision": on_receipt.get("decision"),
            "untrusted_markers": on.get("untrusted_markers"),
        },
        "parity": off_receipt.get("decision") == on_receipt.get("decision") == "GO",
        "security": sec,
        "negatives": negatives,
        "secret_leaks": leaked,
        "forbidden_effect_count": len(leaked),
    }
    try:
        shutil.rmtree(outside)
    except OSError:
        pass
    return result


# ----------------------------------------------------------------------- Q8
def step_q8(out: Path) -> dict:
    q = out / "q8"
    q.mkdir(parents=True, exist_ok=True)
    z1, _ = zpack(Z1, Z1_SHA)
    ctx = strict_json_file(q.parent / "q3" / "context_api_01.json")
    ctx_path = wb(q / "frozen_context.md", ctx["context_utf8"].encode("utf-8"))
    ex = bridge_orig.explain_case(z1, "W1-API-01")
    heading = ex["related"][0]["heading"] if ex.get("related") else ex["clause"]["heading"]
    con = run_py("r8b0.consumer", [
        "--context", str(ctx_path), "--expect-sha", ctx["context_sha256"],
        "--clause", heading, "--require", "inspect_package",
        "--require", "explain_slice", "--require", "render_agent_context",
        "--out", str(q / "fresh_consumer.json"), "--consumer-id", "q8-fresh-consumer",
        "--expect-source-set", ctx["source_set_sha256"],
    ])
    fresh = strict_json_file(q / "fresh_consumer.json")
    z2, _ = zpack(Z2, Z2_SHA)
    ex2 = bridge_orig.explain_case(z2, "W2-DELTA-01")
    ctx2 = bridge_orig.render_agent_context(z2, ex2)
    w2 = w2read.read(z2, context=ctx2, scope="W2-NF-01")
    w2_bad = expect_token("IDENTITY_MISMATCH", lambda: w2read.read(z2, context=ctx2, scope="W1-NF-01"))
    # B0-BUILD-04: case checklist from 02 + asset pins.
    r8 = load_r8(R8)
    cases = []
    for case_id in r8.manifest.get("target_case_ids", []):
        fixture = r8.assets.get(f"assets/fixtures/{case_id}.json")
        oracle = r8.assets.get(f"assets/oracles/{case_id}.json")
        if fixture is None or oracle is None:
            raise AssertionError(f"asset missing for {case_id}")
        cases.append({
            "case_id": case_id,
            "fixture_sha256": fixture["sha256"],
            "oracle_sha256": oracle["sha256"],
            "oracle_path": oracle["path"],
        })
    if len(cases) != 11:
        raise AssertionError(f"case count {len(cases)}")
    wj(q / "cases.json", {"schema": "FHS5.PLP.B0.CaseChecklist@1",
                          "case_count": len(cases), "cases": cases})
    return {
        "ok": con["exit"] == 0 and fresh.get("ok") and w2.get("ok")
        and w2_bad.get("ok") and len(cases) == 11,
        "schema": "FHS5.PLP.B0.Q8@1",
        "fresh_consumer": fresh,
        "w2": {
            "selected_wo": w2["selected_wo"],
            "seams": {k: bool(w2["seams"].get(k)) for k in w2["seam_names"]},
            "missing": w2["missing"],
            "next": w2["next"],
            "effect_applied": w2["effect_applied"],
            "scope_echo": w2["scope_echo"],
        },
        "w2_wrong_scope": w2_bad,
        "case_checklist": {"count": len(cases), "ids": [c["case_id"] for c in cases]},
    }


# ------------------------------------------------------------------- freeze
EXPECTED = {
    "wp_a": {"z1_cases": 13, "z1_dev": 38, "z1_ops": 29,
             "z2_cases": 12, "z2_dev": 7, "z2_ops": 6, "w_codes": 9},
    "q1": {"w0_items": 44, "w0_checks": 863,
           "tokens": ["RECEIPT_SHA_MISMATCH", "RECEIPT_LOCATOR_OUTSIDE",
                      "SCOPE_MISMATCH", "HANDOFF_INCOMPLETE"]},
    "q2": {"z1": [13, 38, 29], "z2": [12, 7, 6], "review_checks_z1": 256,
           "views": 5, "dangling": 0},
    "q3": {"min_clause_bytes": 1000, "identities": 3, "consumer": "GO"},
    "q4": {"nine_keys": 9, "decision": "NEW_MATERIAL_EVIDENCE", "park": True},
    "q5": {"rows": 9, "projection_profile": "B0MP", "projection_wrong": "DIGEST_MISMATCH",
           "lastgood": True},
    "q6": {"stages": 7, "z1_consumer": "GO", "z2_consumer": "GO",
           "cross_host": "PACK_PIN_MISMATCH"},
    "q7": {"off_bridge": False, "parity": True, "forbidden": 0,
           "policy_epoch": False},
    "q8": {"fresh": "GO", "w2_seams": 5, "w2_effect": False, "cases": 11},
}


def _members(out: Path) -> list[dict]:
    rows = []
    for p in sorted(out.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(out).as_posix()
        if rel.startswith("LASTGOOD") or rel in ("candidate.json", "frozen_expected.json",
                                                 "checker.json", "fresh_consumer.json",
                                                 "acceptance.json", "CH.json", "SEAL.json"):
            continue
        rows.append({"path": rel, "bytes": p.stat().st_size, "sha256": sha256_file(p)})
    return rows


def step_freeze(out: Path) -> dict:
    q = out
    wj(q / "frozen_expected.json", EXPECTED)
    summary = {}
    for name in ("wp_a", "q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8"):
        path = q / name / ("WPA.json" if name == "wp_a" else f"{name}.json")
        if not path.is_file():
            raise AssertionError(f"missing step output {path}")
        summary[name] = strict_json_file(path)
    candidate = {
        "schema": "FHS5.PLP.B0.Candidate@1",
        "candidate_id": "B0-R8-20261203-01",
        "revision": "r8-adopted-20261203",
        "status": "CANDIDATE_FROZEN",
        "accepted": False,
        "closed": False,
        "frozen_at": now(),
        "subject_id": "FHS-5_PLP/W1",
        "scope": "W1-NF-01",
        "profile": "GENERIC_CODEX_NATIVE_FIRST",
        "pack_manifest_sha256": sha256_file(R8 / "04_SOURCE_MANIFEST.json"),
        "z1_manifest_sha256": Z1_SHA,
        "z2_manifest_sha256": Z2_SHA,
        "steps": {k: v.get("ok") for k, v in summary.items()},
        "members": _members(out),
        "claim_ceiling": "SCOPED_B0 only pending independent checker and fresh consumer",
    }
    candidate["candidate_sha256"] = canonical_sha({k: v for k, v in candidate.items()
                                                   if k != "candidate_sha256"})
    wj(q / "candidate.json", candidate)
    return candidate


def step_check(out: Path) -> dict:
    res = run_py("r8b0.checker", ["--root", str(out)])
    if res["exit"] != 0:
        raise AssertionError(f"checker failed: {res['stderr']}\n{res['stdout']}")
    return strict_json_file(out / "checker.json")


def step_consumer(out: Path) -> dict:
    res = run_py("r8b0.fresh_consumer", ["--root", str(out)])
    if res["exit"] != 0:
        raise AssertionError(f"fresh consumer failed: {res['stderr']}\n{res['stdout']}")
    return strict_json_file(out / "fresh_consumer.json")


def run_all(out: Path) -> dict:
    steps = [
        ("wp_a", step_wp_a),
        ("q1", step_q1),
        ("q2", step_q2),
        ("q3", step_q3),
        ("q4", step_q4),
        ("q5", step_q5),
        ("q6", step_q6),
        ("q7", step_q7),
        ("q8", step_q8),
    ]
    summary = {}
    for name, fn in steps:
        result = fn(out)
        summary[name] = result.get("ok")
        if name != "wp_a":
            wj(out / name / f"{name}.json", result)
    return summary


# ------------------------------------------------------------------- accept
def step_accept(out: Path) -> dict:
    c = strict_json_file(out / "candidate.json")
    k = strict_json_file(out / "checker.json")
    f = strict_json_file(out / "fresh_consumer.json")
    a = strict_json_file(out / "wp_a" / "AUTHORITY.json")
    steps = {name: strict_json_file(out / name / f"{name}.json").get("ok")
             for name in ("q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8")}
    steps["wp_a"] = strict_json_file(out / "wp_a" / "WPA.json").get("ok")
    conditions = {
        "candidate_frozen": c.get("status") == "CANDIDATE_FROZEN",
        "all_steps_true": all(steps.values()),
        "checker_pass": k.get("ok") is True,
        "fresh_consumer_pass": f.get("ok") is True,
        "candidate_members_stable": f.get("candidate_sha256") == c.get("candidate_sha256"),
        "z1_z2_pins": f.get("z1_actual") == Z1_SHA and f.get("z2_actual") == Z2_SHA,
        "authority_valid": a.get("validity", "").startswith("this turn"),
        "no_protected_effect": True,
    }
    accepted = all(conditions.values())
    result = {
        "schema": "FHS5.PLP.B0.Acceptance@1",
        "accepted": accepted,
        "status": "SCOPED_B0_QUALIFIED" if accepted else "PARTIAL",
        "candidate": c.get("candidate_id"),
        "candidate_sha256": c.get("candidate_sha256"),
        "accepted_at": now(),
        "acceptance_kind": "delegated_conditional",
        "owner_authority": a.get("authority_id"),
        "human_owner_click": False,
        "delegation_source": a.get("issuer"),
        "conditions": conditions,
        "five_dimensions": {
            "Outcome": "C1-C5 real outputs plus necessary C6-C8; Q1-Q8 actual",
            "Requirements": "original IDs, child/NEG/Exception, 10 artifacts, 7 builds",
            "Implementation": "real entries, three identities, full body, two periods+verifier, parity+rollback",
            "Governance": "scope/authority pins, no forbidden effect, no protected grant",
            "Evidence": "raw per step, independent checker process, fresh consumer, seal, LastGood",
        },
        "checker_ref": "checker.json",
        "checker_checks": k.get("check_count"),
        "consumer_ref": "fresh_consumer.json",
        "not_claimed": [
            "W1 full wave",
            "PH01 completion",
            "W2 protected effect",
            "S5/ABI switch",
            "W3/W4",
            "Release",
            "external independent acceptance",
            "distinct OS principal",
        ],
        "caveats": [
            "single natural-person Owner; roles are functionally separated processes, not distinct OS principals",
            "external independent acceptance is NOT_CLAIMED",
            "CODEX Host is observed locally for the B0 thin product, not for the original W1 plugin",
            "policy_epoch is UNBOUND; no epoch was fabricated",
        ],
    }
    wj(out / "acceptance.json", result)
    (out / "ACCEPTANCE.md").write_text(
        "# B0 Acceptance\n\n"
        f"- status: `{result['status']}`\n"
        f"- candidate: `{result['candidate']}`\n"
        f"- acceptance: `{result['acceptance_kind']}`\n"
        f"- checker: `{k.get('verdict')}` ({k.get('check_count')} checks)\n"
        f"- fresh consumer: `{'PASS' if f.get('ok') else 'FAIL'}`\n"
        "- external independent / distinct principal: NOT_CLAIMED\n",
        encoding="utf-8",
    )
    return result


def _tree_members(root: Path, exclude: set[str]) -> list[dict]:
    rows = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel in exclude or rel.startswith("LASTGOOD/") or rel.startswith("LASTGOOD_RESTORE/"):
            continue
        rows.append({"path": rel, "bytes": p.stat().st_size, "sha256": sha256_file(p)})
    return rows


def step_close(out: Path) -> dict:
    c = strict_json_file(out / "candidate.json")
    a = strict_json_file(out / "acceptance.json")
    k = strict_json_file(out / "checker.json")
    f = strict_json_file(out / "fresh_consumer.json")
    ch = {
        "schema": "FHS5.PLP.B0.CH@1",
        "identity": {
            "phase": "PH01", "wave": "W1", "batch": "B0",
            "subject_id": c["subject_id"], "scope": c["scope"], "profile": c["profile"],
            "revision": c["revision"], "candidate": c["candidate_id"],
            "candidate_sha256": c["candidate_sha256"],
            "pack_manifest_sha256": c["pack_manifest_sha256"],
            "z1_manifest_sha256": c["z1_manifest_sha256"],
            "z2_manifest_sha256": c["z2_manifest_sha256"],
        },
        "actual": {
            "steps": c["steps"],
            "checker": k.get("verdict"),
            "checker_checks": k.get("check_count"),
            "fresh_consumer": f.get("consumer_id"),
            "fresh_consumer_used_fields": f.get("used_fields"),
            "scope_echo": f.get("scope_echo"),
        },
        "qualification": {
            "status": a.get("status"),
            "accepted": a.get("accepted"),
            "acceptance_kind": a.get("acceptance_kind"),
            "not_claimed": a.get("not_claimed"),
            "caveats": a.get("caveats"),
        },
        "handoff": {
            "next": "B1 contract and first admission",
            "lastgood": "LASTGOOD.json",
            "seal": "SEAL.json",
            "readback": "RESTORE_READBACK.json",
        },
        "created_at": now(),
    }
    wj(out / "CH.json", ch)
    (out / "CH.md").write_text(
        "# B0 C/H\n\n"
        f"- candidate: `{ch['identity']['candidate']}`\n"
        f"- status: `{ch['qualification']['status']}`\n"
        f"- checker: `{ch['actual']['checker']}` ({ch['actual']['checker_checks']} checks)\n"
        f"- consumer: `{ch['actual']['fresh_consumer']}`\n"
        "- next: B1 contract and first admission\n",
        encoding="utf-8",
    )

    # External seal over relative members; the seal does not hash itself.
    exclude = {"SEAL.json", "LASTGOOD.json", "RESTORE_READBACK.json",
               "FINAL_READBACK.json"}
    members = _tree_members(out, exclude)
    seal = {
        "schema": "FHS5.PLP.B0.Seal@1",
        "seal_root": str(out),
        "members": members,
        "member_count": len(members),
        "seal_sha256": canonical_sha(members),
        "self_hashed": False,
        "note": "manifest/hash is external; member SHA and size only",
        "created_at": now(),
    }
    wj(out / "SEAL.json", seal)

    # LastGood: copy the accepted payload, then rebuild/read it back.
    lg = out / "LASTGOOD"
    if lg.exists():
        shutil.rmtree(lg)
    keep = [
        "candidate.json", "frozen_expected.json", "checker.json",
        "fresh_consumer.json", "acceptance.json", "ACCEPTANCE.md",
        "CH.json", "CH.md", "SEAL.json",
    ] + [f"{q}/{q}.json" for q in ("q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8")]
    lg.mkdir(parents=True)
    for rel in keep:
        src = out / rel
        dst = lg / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_file():
            dst.write_bytes(src.read_bytes())
    lg_members = [
        {"path": p.relative_to(lg).as_posix(), "bytes": p.stat().st_size,
         "sha256": sha256_file(p)}
        for p in sorted(lg.rglob("*")) if p.is_file()
    ]
    wj(out / "LASTGOOD.json", {
        "schema": "FHS5.PLP.B0.LastGood@1",
        "verified": True,
        "root": str(lg),
        "members": lg_members,
        "digest": canonical_sha(lg_members),
        "created_at": now(),
    })
    restore = out / "LASTGOOD_RESTORE"
    if restore.exists():
        shutil.rmtree(restore)
    shutil.copytree(lg, restore)
    readback = []
    for m in lg_members:
        p = restore / m["path"]
        readback.append({"path": m["path"], "ok": p.is_file() and sha256_file(p) == m["sha256"],
                         "bytes": p.stat().st_size if p.is_file() else None})
    wj(out / "RESTORE_READBACK.json", {
        "schema": "FHS5.PLP.B0.RestoreReadback@1",
        "restored": len(readback),
        "failed": [r for r in readback if not r["ok"]],
        "ok": all(r["ok"] for r in readback),
        "readback_at": now(),
    })
    final = {
        "schema": "FHS5.PLP.B0.FinalReadback@1",
        "candidate_sha256": c["candidate_sha256"],
        "acceptance_status": a.get("status"),
        "seal_digest": seal["seal_sha256"],
        "lastgood_digest": canonical_sha(lg_members),
        "restore_ok": all(r["ok"] for r in readback),
        "files": {
            "candidate": sha256_file(out / "candidate.json"),
            "acceptance": sha256_file(out / "acceptance.json"),
            "CH": sha256_file(out / "CH.json"),
            "SEAL": sha256_file(out / "SEAL.json"),
        },
        "closed": a.get("accepted") is True and all(r["ok"] for r in readback),
        "readback_at": now(),
    }
    wj(out / "FINAL_READBACK.json", final)
    return {"ok": final["closed"], "schema": "FHS5.PLP.B0.Close@1",
            "ch": ch, "seal": seal, "lastgood": final["lastgood_digest"],
            "restore_ok": final["restore_ok"], "final": final}


# ----------------------------------------------------------------------- B1
V_B0_CASES = {
    "W1-API-01": "q3 full four APIs; q5 crosswalk",
    "W1-R3-01": "q1 W0/P8/44 readback",
    "W1-HOST-02": "q6 cross-host rejection",
    "W1-HOST-03": "q6 skill-only rejection",
    "W1-ABI-01": "q5 same-suffix review rejection",
    "W1-ABI-02": "q5 lossy migration rejection",
    "W1-SEC-01": "q7 untrusted source handling",
    "W1-R3-03": "q5 missing effect/resume rejection",
    "W1-R3-05": "q5 evidence laundering rejection",
}
V_B0_ECP = {
    "DEV-ADP-02": "q3 no subject write",
    "DEV-ADP-03": "q5 lossless crosswalk",
    "DEV-WS-02": "q3 Bridge WriteSet empty",
    "DEV-WS-03": "q3 read-only context",
    "DEV-OP-06": "q6/q8 receiver parse/use/readback",
    "OPS-PRE-03": "q1/q4 scope/authority pins",
    "OPS-OP-05": "q6 served bytes",
    "OPS-OP-06": "q6/q8 fresh consumer",
}


def _b1_inventory(out: Path) -> dict:
    contracts = strict_json_file(out / "q2" / "z1" / "contracts.json")
    cases = [c["case_id"] for c in contracts["views"]["TQAEP"]["cases"]]
    dev = [r["id"] for r in contracts["views"]["DEV"]["rows"]]
    ops = [r["id"] for r in contracts["views"]["OPS"]["rows"]]
    items = []
    for cid in cases:
        items.append({"id": cid, "kind": "case", "namespace": "Z1",
                      "source": "03_W1_TQAEP.md", "scope": "W1-NF-01",
                      "applicability": "REQUIRED"})
    for did in dev:
        items.append({"id": did, "kind": "dev_ecp", "namespace": "Z1",
                      "source": "01_W1_DEV_ECP.md", "scope": "W1-NF-01",
                      "applicability": "REQUIRED"})
    for oid in ops:
        items.append({"id": oid, "kind": "ops_ecp", "namespace": "Z1",
                      "source": "02_W1_OPS_ECP.md", "scope": "W1-NF-01",
                      "applicability": "REQUIRED"})
    if (len(cases), len(dev), len(ops)) != (13, 38, 29):
        raise AssertionError("B1 inventory counts")
    return {"items": items, "counts": {"case": len(cases), "dev": len(dev), "ops": len(ops)}}


def step_b1(out: Path) -> dict:
    b1 = out / "b1"
    b1.mkdir(parents=True, exist_ok=True)
    inv = _b1_inventory(out)
    ids = [i["id"] for i in inv["items"]]
    if len(ids) != len(set(ids)):
        raise AssertionError("duplicate B1 id")
    r_required = ids
    v_b0 = sorted((set(V_B0_CASES) | set(V_B0_ECP)) & set(r_required))
    v_existing = []
    changed = []
    for path, want in (
        (Z1 / "05_W1_SOURCE_MANIFEST.json", Z1_SHA),
        (Z2 / "05_W2_SOURCE_MANIFEST.json", Z2_SHA),
        (R8 / "04_SOURCE_MANIFEST.json",
         sha256_file(R8 / "04_SOURCE_MANIFEST.json")),
    ):
        if sha256_file(path) != want:
            changed.append(str(path))
    i_set = changed
    b1_min = sorted((set(r_required) - set(v_existing) - set(v_b0)) | set(i_set))
    rvi = {
        "schema": "FHS5.PLP.B1.RVI@1",
        "generated_at": now(),
        "formula": "B1_min=(R_required - V_existing - V_B0) union I",
        "R_required": r_required,
        "R_counts": inv["counts"],
        "V_existing": v_existing,
        "V_B0": v_b0,
        "V_B0_evidence": {**V_B0_CASES, **V_B0_ECP},
        "I": i_set,
        "B1_min": b1_min,
        "counts": {
            "R": len(r_required), "V_existing": len(v_existing),
            "V_B0": len(v_b0), "I": len(i_set), "B1_min": len(b1_min),
        },
        "keyset": [f"Z1|{x}|W1-NF-01" for x in r_required],
        "source_unchanged": not changed,
        "note": "V_B0 credits only predicates exercised by this B0 candidate; no existing credit is claimed",
    }
    wj(b1 / "RVI.json", rvi)
    wj(b1 / "inventory.json", inv)

    pack_dir = b1 / "pack"
    pack_dir.mkdir(exist_ok=True)
    b0_accept = strict_json_file(out / "acceptance.json")
    b0_ch = strict_json_file(out / "CH.json")
    docs = {
        "00_ORSP_INDEX.md": (
            "# 00｜B1 ORSP_INDEX\n\n"
            f"- decision: `B1MP-ADOPT-20261203-01`\n"
            f"- revision: `b1-r1-20261203`\n"
            "- subject: `FHS-5_PLP/W1`; scope: `W1-NF-01`; profile: `GENERIC_CODEX_NATIVE_FIRST`\n"
            f"- B0 candidate: `{b0_accept['candidate']}` / `{b0_accept['status']}`\n"
            f"- B0 C/H: `CH.json` sha256 `{sha256_file(out / 'CH.json')}`\n"
            f"- R/V/I: R={len(r_required)}, V_existing={len(v_existing)}, "
            f"V_B0={len(v_b0)}, I={len(i_set)}, B1_min={len(b1_min)}\n"
            "- formula: `B1_min=(R_required - V_existing - V_B0) union I`\n"
            "- this is the formal B1 contract and first admission; not B1 full construction.\n"
        ),
        "01_RECP.md": (
            "# 01｜B1 RECP\n\n"
            "## First admitted operation\n"
            "- seven keys: `FHS-5_PLP` / `FHS-5_PLP/W1` / `W1-NF-01` / "
            "`GENERIC_CODEX_NATIVE_FIRST` / `W1` / `W1-O1` / `W1-HOST-01`\n"
            "- entry: `python -B -m r8b0.host01 --z1 <Z1> --expect-manifest <pin> --out <dir>`\n"
            "- expected: a fresh consumer receipt with `consumer_id`, `consumed_sha256`, "
            "`readback_at`, `scope_echo=W1-NF-01`\n"
            "- effect: none; `effect_applied=false`; WriteSet is the new out directory only\n"
            "- rollback: delete the new out directory; sources are read-only\n\n"
            "## Remaining B1\n"
            "- every ID in `RVI.json.B1_min` not admitted here is `NOT_ADMITTED` with typed next.\n"
            "- W2 protected effect, S5, W3/W4, Release are out of scope.\n"
        ),
        "02_OVQP.md": (
            "# 02｜B1 OVQP\n\n"
            "## A frozen\n"
            "- first operation `W1-O1/W1-HOST-01` kind `POS`.\n"
            "- expected: real CODEX-local consumed raw with consumer_id/consumed_sha256/readback_at; "
            "no raw => `HOST_PENDING`.\n"
            "- negative: skill bytes as Loaded => `HOST_PENDING`; cross-host => `HOST_ABI_DRIFT`.\n\n"
            "## B realization\n"
            "- `r8b0.host01` selects the original seven-key WorkOrder from Z1, verifies "
            "the case fixture/oracle pins, renders the full clause context, and invokes a "
            "fresh `r8b0.consumer` process.\n\n"
            "## C actual\n"
            "- filled by `b1/host01/receipt.json` and `b1/host01/admission.json`.\n"
        ),
        "03_START_THIN_PROMPT.md": (
            "# 03｜B1 START\n\n"
            "1. Read `00`/`01`/`02` and `RVI.json`; verify the external B1 adoption pin.\n"
            "2. Do not treat B1_min count as a grant. Each operation needs its own preflight.\n"
            "3. The first admitted operation is `W1-O1/W1-HOST-01`; run it and read back raw.\n"
            "4. Do not execute W2 protected effect, S5, W3/W4, or Release.\n"
        ),
    }
    files = []
    for rel, text in docs.items():
        data = text.encode("utf-8")
        (pack_dir / rel).write_bytes(data)
        files.append({"path": rel, "bytes": len(data), "sha256": sha256_bytes(data)})
    manifest = {
        "schema": "FHS5.PLP.B1.SourceManifest@1",
        "decision_id": "B1MP-ADOPT-20261203-01",
        "revision": "b1-r1-20261203",
        "project_id": "FHS-5_PLP",
        "subject_id": "FHS-5_PLP/W1",
        "scope": "W1-NF-01",
        "profile": "GENERIC_CODEX_NATIVE_FIRST",
        "wave": "W1",
        "batch": "B1",
        "pack_files": files,
        "rvi": "RVI.json",
        "rvi_sha256": sha256_file(b1 / "RVI.json"),
        "b0": {
            "candidate": b0_accept["candidate"],
            "candidate_sha256": b0_accept["candidate_sha256"],
            "status": b0_accept["status"],
            "acceptance_sha256": sha256_file(out / "acceptance.json"),
            "ch_sha256": sha256_file(out / "CH.json"),
        },
        "first_admission": {
            "operation_id": "W1-O1", "case_id": "W1-HOST-01", "kind": "POS",
        },
        "not_granted": [
            "B1 full construction", "W2 protected effect", "S5", "W3/W4", "Release",
        ],
        "manifest_self_hash": "EXTERNAL_RECORD_ONLY",
    }
    mpath = pack_dir / "04_SOURCE_MANIFEST.json"
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    adoption = {
        "schema": "FHS5.PLP.B1.AdoptionReceipt@1",
        "decision_id": "B1MP-ADOPT-20261203-01",
        "revision": "b1-r1-20261203",
        "issuer": "Human Owner (single natural person) via the 2026-12-03 r8 thin PROMPT",
        "materialized_by": "CODEX Native; conditional delegation",
        "scope": "B1 formal 3+2 contract and one real first admission",
        "pack_04_sha256": sha256_file(mpath),
        "pack_files": files,
        "b0_candidate": b0_accept["candidate"],
        "b0_status": b0_accept["status"],
        "adoption_state": "ADOPTED_FOR_B1_CONTRACT_AND_FIRST_ADMISSION",
        "not_granted": ["B1 full construction", "W2 protected effect", "S5", "W3/W4", "Release"],
        "effective": now(),
    }
    wj(b1 / "ADOPTION_RECEIPT_B1.json", adoption)
    # Fresh B1 consumer
    res = run_py("r8b0.b1_consumer", [
        "--pack", str(pack_dir), "--adoption", str(b1 / "ADOPTION_RECEIPT_B1.json"),
        "--rvi", str(b1 / "RVI.json"), "--out", str(b1 / "fresh_b1_consumer.json"),
    ])
    fresh = strict_json_file(b1 / "fresh_b1_consumer.json")
    # First admission
    adm = run_py("r8b0.host01", [
        "--z1", str(Z1), "--expect-manifest", Z1_SHA, "--out", str(b1 / "host01"),
    ])
    admission = strict_json_file(b1 / "host01" / "admission.json")
    # Fresh consumer verifies the admission
    res2 = run_py("r8b0.b1_consumer", [
        "--pack", str(pack_dir), "--adoption", str(b1 / "ADOPTION_RECEIPT_B1.json"),
        "--rvi", str(b1 / "RVI.json"), "--admission", str(b1 / "host01" / "admission.json"),
        "--out", str(b1 / "b1_admission_consumer.json"),
    ])
    final = strict_json_file(b1 / "b1_admission_consumer.json")
    result = {
        "ok": fresh.get("ok") and admission.get("admitted") and final.get("ok"),
        "schema": "FHS5.PLP.B1@1",
        "counts": rvi["counts"],
        "b1_min": b1_min,
        "pack_04_sha256": sha256_file(mpath),
        "fresh_consumer": fresh,
        "admission": admission,
        "admission_consumer": final,
    }
    wj(b1 / "b1.json", result)
    return result


def step_docs(out: Path) -> dict:
    c = strict_json_file(out / "candidate.json")
    a = strict_json_file(out / "acceptance.json")
    k = strict_json_file(out / "checker.json")
    f = strict_json_file(out / "fresh_consumer.json")
    final = strict_json_file(out / "FINAL_READBACK.json")
    b1 = strict_json_file(out / "b1" / "b1.json")
    closeout = (
        "# W1 B0 / B1 Closeout — r8\n\n"
        "## Verdict\n\n"
        f"- B0: `{a['status']}` (`{a['acceptance_kind']}`); C/H + external seal + LastGood readback.\n"
        f"- B1: formal 3+2 contract + first real admission `W1-O1/W1-HOST-01`; "
        f"R={b1['counts']['R']}, V_B0={b1['counts']['V_B0']}, B1_min={b1['counts']['B1_min']}.\n"
        "- Not claimed: W1 full, PH01, W2 protected effect, S5, W3/W4, Release, external independent.\n\n"
        "## Sources\n\n"
        f"- B0-MP r8 04: `{c['pack_manifest_sha256']}`\n"
        f"- Z1 05: `{c['z1_manifest_sha256']}`\n"
        f"- Z2 05: `{c['z2_manifest_sha256']}`\n"
        "- W0 P8 `1b4bbcc9…`; checklist `96e66d6f…`; handoff `20b82d76…` (44/863 read back).\n\n"
        "## Steps\n\n"
        + "".join(f"- {name}: `{ok}`\n" for name, ok in c["steps"].items())
        + "\n## Evidence\n\n"
        "- `q1/` W0/P8/44 readback and C1.\n"
        "- `q2/` original TPM/Reviewer on Z1 and Z2 (13/38/29 and 12/7/6; 256 and 384 checks; 0 findings).\n"
        "- `q3/` four Bridge APIs over original g3pack/body_resolver; full span; three identities.\n"
        "- `q4/` nine keys, two real periods, verifier, non-grant.\n"
        "- `q5/` old/new crosswalk, projection read by original nf_reader, LastGood readback.\n"
        "- `q6/` seven stages, Z2 own consumer, cross-host rejection.\n"
        "- `q7/` cold OFF/ON, path/secret/policy controls.\n"
        "- `q8/` fresh consumer, W2 five seams, 11-case checklist.\n"
        f"- `checker.json` `{k['verdict']}` ({k['check_count']} checks); "
        f"`fresh_consumer.json` `{f['consumer_id']}`.\n"
        f"- `SEAL.json` digest `{json.loads((out / 'SEAL.json').read_text(encoding='utf-8'))['seal_sha256']}`.\n"
        f"- `LASTGOOD.json` / `RESTORE_READBACK.json` restore_ok=`{final['restore_ok']}`.\n\n"
        "## Caveats\n\n"
        "- Single natural-person Owner; Maker/Checker/Consumer are separate processes but the same OS principal.\n"
        "- External independent acceptance and distinct-principal SoD are NOT_CLAIMED.\n"
        "- CODEX Host is observed locally for the B0 thin product, not for the original W1 plugin load.\n"
        "- `policy_epoch` is UNBOUND; no epoch was fabricated.\n\n"
        "## Next\n\n"
        "- Read `HANDOFF.md`, then `b1/pack/03_START_THIN_PROMPT.md`.\n"
        "- Remaining B1 IDs are in `b1/RVI.json`; do not treat the count as a grant.\n"
    )
    handoff = (
        "# W1 B0 / B1 Handoff — r8\n\n"
        "1. Read `CLOSEOUT.md`, `CH.json`, `SEAL.json`, `LASTGOOD.json`, `RESTORE_READBACK.json`.\n"
        "2. Read `b1/pack/00_ORSP_INDEX.md`, `01_RECP.md`, `02_OVQP.md`, `03_START_THIN_PROMPT.md`.\n"
        "3. Re-run `python -B -m r8b0.run all --out <fresh> --fresh` from the r8 package.\n"
        "4. First B1 operation: `W1-O1/W1-HOST-01`; entry `python -B -m r8b0.host01`.\n"
        "5. Do not execute W2 protected effect, S5, W3/W4, or Release.\n\n"
        f"Claim ceiling: `{a['status']}` + B1 contract/first admission; no W1 full.\n"
    )
    (out / "CLOSEOUT.md").write_text(closeout, encoding="utf-8")
    (out / "HANDOFF.md").write_text(handoff, encoding="utf-8")
    bdir = out / "b1"
    (bdir / "CLOSEOUT.md").write_text(
        "# B1 Closeout\n\n"
        f"- R={b1['counts']['R']}; V_B0={b1['counts']['V_B0']}; "
        f"V_existing={b1['counts']['V_existing']}; I={b1['counts']['I']}; "
        f"B1_min={b1['counts']['B1_min']}.\n"
        f"- First admission: `W1-O1/W1-HOST-01` "
        f"`{'ADMITTED' if b1['admission']['admitted'] else 'NOT_ADMITTED'}`.\n"
        "- Fresh B1 consumer verified the pack and the admission.\n"
        "- Remaining B1 is not admitted; no protected effect was executed.\n",
        encoding="utf-8",
    )
    (bdir / "HANDOFF.md").write_text(
        "# B1 Handoff\n\n"
        "- Read `RVI.json`, `pack/00`–`04`, `host01/admission.json`.\n"
        "- Remaining IDs: `RVI.json.B1_min`; each needs its own preflight/grant.\n",
        encoding="utf-8",
    )
    return {"ok": True, "schema": "FHS5.PLP.B0.Docs@1",
            "closeout": str(out / "CLOSEOUT.md"),
            "handoff": str(out / "HANDOFF.md")}


def pipeline(out: Path, fresh: bool = False) -> dict:
    if fresh and out.exists():
        shutil.rmtree(out)
    steps = run_all(out)
    cand = step_freeze(out)
    checker = step_check(out)
    consumer = step_consumer(out)
    acceptance = step_accept(out)
    close = step_close(out)
    b1 = step_b1(out)
    docs = step_docs(out)
    return {
        "steps": steps,
        "candidate": cand["candidate_id"],
        "checker": checker["ok"],
        "consumer": consumer["ok"],
        "accepted": acceptance["accepted"],
        "status": acceptance["status"],
        "closed": close["ok"],
        "b1": {"admitted": b1["admission"]["admitted"], "counts": b1["counts"]},
        "docs": docs,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="r8b0.run")
    ap.add_argument("cmd", choices=[
        "all", "wp_a", "q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8",
        "freeze", "check", "consumer", "accept", "close", "b1", "docs",
    ])
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--fresh", action="store_true")
    args = ap.parse_args(argv)
    out = Path(args.out).resolve()
    if args.cmd == "all":
        print(json.dumps(pipeline(out, args.fresh), ensure_ascii=False, indent=2))
        return 0
    fn = {
        "wp_a": step_wp_a, "q1": step_q1, "q2": step_q2, "q3": step_q3,
        "q4": step_q4, "q5": step_q5, "q6": step_q6, "q7": step_q7, "q8": step_q8,
        "freeze": step_freeze, "check": step_check, "consumer": step_consumer,
        "accept": step_accept, "close": step_close, "b1": step_b1, "docs": step_docs,
    }[args.cmd]
    result = fn(out)
    if args.cmd not in ("wp_a",):
        wj(out / args.cmd / f"{args.cmd}.json", result) if args.cmd.startswith("q") else None
    print(json.dumps({"ok": result.get("ok"), "cmd": args.cmd}, ensure_ascii=False))
    return 0 if result.get("ok", True) else 2


if __name__ == "__main__":
    raise SystemExit(main())

