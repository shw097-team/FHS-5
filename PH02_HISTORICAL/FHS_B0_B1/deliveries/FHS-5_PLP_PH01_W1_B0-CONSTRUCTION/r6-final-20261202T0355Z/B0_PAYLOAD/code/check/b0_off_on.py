#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OFF / ON semantics plus two product paths on one bounded task.

Product POS: the Native direct path and the Guide/Bridge path must resolve
the same named clause (same id, span, text digest), and a fresh consumer must
use that clause text.

Controls (not product POS): cold-off module isolation, environment-flag
rejection, and an OFF/ON gate where ON is a labelled TEST fixture confined to
scratch.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402

c.bootstrap()

import b0_g3_bridge as bridge  # noqa: E402
import body_resolver as br  # noqa: E402
import off_isolation as oi  # noqa: E402


def _pick(clauses: list[dict]) -> dict:
    best = None
    for s in clauses:
        if s.get("is_heading_only"):
            continue
        score = (2 if s.get("negatives") else 0) + (1 if s.get("parent") else 0) \
            + (1 if s.get("children") else 0)
        if best is None or score > best[0]:
            best = (score, s)
    if not best or best[0] == 0:
        raise c.B0Error("BODY_RESOLVER_UNBOUND", "no semantic clause")
    return best[1]


def _score_from_sections(exp: dict) -> dict:
    best = None
    for s in exp["sections"]:
        score = (2 if s.get("negatives") else 0) + (1 if s.get("parent") else 0) \
            + (1 if s.get("children") else 0)
        if best is None or score > best[0]:
            best = (score, s)
    if not best or best[0] == 0:
        raise c.B0Error("BODY_RESOLVER_UNBOUND", "no semantic clause")
    return best[1]


def product_two_paths_v1(pack: str, expect_sha: str, out_dir: Path) -> dict:
    # Path A: cold Native subprocess (body_resolver only)
    env = {k: v for k, v in os.environ.items()
           if k not in ("PYTHONPATH", "PYTHONHOME", "PYTHONSTARTUP")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    probe = subprocess.run(
        [sys.executable, "-B", str(Path(__file__).with_name("b0_native_probe.py")),
         "--pack", pack, "--path", "00_W1_PI_PD.md", "--match", "Bridge"],
        capture_output=True, env=env, timeout=300)
    if probe.returncode != 0:
        raise c.B0Error("BODY_RESOLVER_UNBOUND", probe.stderr.decode("utf-8", "replace")[:200])
    native = json.loads(probe.stdout.decode("utf-8", "replace"))
    native_sha = native["text_sha256"]

    # Path B: Guide/Bridge ON subprocess on the same clause
    bout = out_dir / "bridge_clause.json"
    bproc = subprocess.run(
        [sys.executable, "-B", str(Path(bridge.__file__)), "clause",
         "--pack", pack, "--path", native["path"],
         "--heading", native["heading"],
         "--expected-manifest-sha256", expect_sha, "--out", str(bout)],
        capture_output=True, timeout=300)
    if bproc.returncode != 0:
        raise c.B0Error("BODY_RESOLVER_UNBOUND", bproc.stderr.decode("utf-8", "replace")[:200])
    resolved = c.load_json(bout)[0]
    bridge_sha = c.sha256_bytes(resolved["full_text"].encode("utf-8"))

    compare = {
        "clause_id_equal": native["clause_id"] == resolved["clause"]["clause_id"],
        "path_equal": native["path"] == resolved["path"],
        "line_start_equal": native["line_start"] == resolved["line_start"],
        "line_end_equal": native["line_end"] == resolved["line_end"],
        "text_sha_equal": native_sha == bridge_sha,
        "negatives_equal": native["negatives"] == len(resolved["negatives"]),
    }

    exp = bridge.explain_slice(pack, "dev", None, expect_sha)
    ctx = bridge.render_agent_context(exp, "Codex")
    served_text = "\n".join([
        ctx["context_utf8"].rstrip(), "",
        "## NAMED OPERATION", "",
        "- work_order: W1-D2",
        "- case_id: W1-API-01",
        f"- clause_id: {native['clause_id']}",
        f"- clause_text_sha256: {native_sha}",
        "", "## CLAUSE TEXT", "", native["text"], "", "END CLAUSE TEXT", "",
    ])
    sd = out_dir / "served"
    sd.mkdir(parents=True, exist_ok=True)
    sp = sd / "context.md"
    sp.write_text(served_text, encoding="utf-8", newline="\n")
    served_sha = c.sha256_file(sp)
    consumer = Path(__file__).with_name("b0_served_consumer.py")
    rec_path = out_dir / "consumed_receipt.json"
    r = subprocess.run([sys.executable, "-B", str(consumer), "--served", str(sp),
                        "--out-dir", str(out_dir / "consumed"),
                        "--consumer-id", "offon-consumer-" + str(__import__("os").getpid()),
                        "--expected-served-sha", served_sha,
                        "--out", str(rec_path)], capture_output=True, timeout=300)
    rec = c.load_json(rec_path)[0] if rec_path.is_file() else None
    used = (rec or {}).get("used_fields") or {}
    consumer_ok = bool(rec and rec.get("readback_verified")
                       and used.get("clause_id") == native["clause_id"]
                       and used.get("clause_text_sha256") == native_sha)
    return {
        "task": "resolve the same W1-API-01 clause by two product paths and consume it",
        "native_direct": {"clause_id": native["clause_id"],
                          "line_start": native["line_start"],
                          "line_end": native["line_end"],
                          "text_sha256": native_sha,
                          "negatives": native["negatives"]},
        "guide_bridge": {"clause_id": resolved["clause"]["clause_id"],
                         "line_start": resolved["line_start"],
                         "line_end": resolved["line_end"],
                         "text_sha256": bridge_sha,
                         "negatives": len(resolved["negatives"])},
        "compare": compare,
        "consumed": {"consumer_exit": r.returncode,
                     "used_clause": used.get("clause_id"),
                     "used_text_sha256": used.get("clause_text_sha256"),
                     "ok": consumer_ok},
        "pass": all(compare.values()) and consumer_ok,
    }


OP = {
    "api": "explain_slice",
    "response_terms": "children, NEG, Exception, missing, semantic_state",
    "failure_tokens": "SEMANTICS_ORIGINAL_READER_UNBOUND",
}


def _served_text(identity: dict, path: str, line_start: int, line_end: int,
                 clause_id: str, text_sha: str, clause_text: str,
                 producer: str, artifact_sha: str) -> str:
    return "\n".join([
        "# B0 served clause",
        "",
        f"- subject_id: {identity['subject']}",
        f"- scope: {identity['scope']}",
        f"- manifest_sha256: {identity['manifest_sha256']}",
        "- work_order: W1-D2",
        "- case_id: W1-API-01",
        f"- clause_id: {clause_id}",
        f"- clause_text_sha256: {text_sha}",
        f"- path: {path}",
        f"- line_start: {line_start}",
        f"- line_end: {line_end}",
        f"- producer: {producer}",
        f"- producer_artifact_sha256: {artifact_sha}",
        "",
        "## OPERATION EXPECTED",
        "",
        f"- api: {OP['api']}",
        f"- response_terms: {OP['response_terms']}",
        f"- failure_tokens: {OP['failure_tokens']}",
        "",
        "END OPERATION EXPECTED",
        "",
        "## CLAUSE TEXT",
        "",
        clause_text,
        "",
        "END CLAUSE TEXT",
        "",
    ])


def _consume(served: Path, out_dir: Path, consumer_id: str,
             identity: dict) -> dict:
    rec_path = out_dir / "consumed_receipt.json"
    consumer = Path(__file__).with_name("b0_served_consumer.py")
    r = subprocess.run(
        [sys.executable, "-B", str(consumer), "--served", str(served),
         "--out-dir", str(out_dir / "consumed"),
         "--consumer-id", consumer_id,
         "--expected-served-sha", c.sha256_file(served),
         "--expect-subject", identity["subject"],
         "--expect-scope", identity["scope"],
         "--out", str(rec_path)],
        capture_output=True, timeout=300)
    rec = c.load_json(rec_path)[0] if rec_path.is_file() else None
    used = (rec or {}).get("used_fields") or {}
    token = None
    try:
        token = json.loads(r.stdout.decode("utf-8")).get("token")
    except Exception:  # noqa: BLE001 - absence of a token is evidence
        pass
    return {
        "exit": r.returncode,
        "token": token,
        "stdout_sha256": c.sha256_bytes(r.stdout),
        "stderr_sha256": c.sha256_bytes(r.stderr),
        "receipt": rec,
        "used": used,
        "ok": bool(r.returncode == 0 and rec
                   and rec.get("readback_verified")
                   and used.get("semantic_ok")
                   and used.get("api") == OP["api"]),
    }


def product_two_paths(pack: str, expect_sha: str, out_dir: Path) -> dict:
    """OFF and ON are independent operations with independent consumers."""
    man, mraw = c.load_json(Path(pack) / "05_W1_SOURCE_MANIFEST.json")
    identity = {
        "subject": man.get("subject_id"),
        "scope": man.get("scope"),
        "manifest_sha256": c.sha256_bytes(mraw),
    }
    if identity["manifest_sha256"] != expect_sha:
        raise c.B0Error("SOURCE_INTEGRITY_FAILED", "manifest pin")

    # OFF: cold Native subprocess (body_resolver only), own served bytes
    env = {k: v for k, v in os.environ.items()
           if k not in ("PYTHONPATH", "PYTHONHOME", "PYTHONSTARTUP")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    probe = subprocess.run(
        [sys.executable, "-B", str(Path(__file__).with_name("b0_native_probe.py")),
         "--pack", pack, "--path", "00_W1_PI_PD.md", "--match", "Bridge"],
        capture_output=True, env=env, timeout=300)
    if probe.returncode != 0:
        raise c.B0Error("BODY_RESOLVER_UNBOUND",
                        probe.stderr.decode("utf-8", "replace")[:200])
    native = json.loads(probe.stdout.decode("utf-8", "replace"))
    native_sha = native["text_sha256"]
    off_dir = out_dir / "off"
    off_dir.mkdir(parents=True, exist_ok=True)
    off_served = off_dir / "served.md"
    off_served.write_text(
        _served_text(identity, native["path"], native["line_start"],
                     native["line_end"], native["clause_id"], native_sha,
                     native["text"], "native_body_resolver",
                     c.sha256_bytes(probe.stdout)),
        encoding="utf-8", newline="\n")
    off = _consume(off_served, off_dir, "off-native-" + str(os.getpid()),
                   identity)

    # ON: Guide/Bridge subprocess, own served bytes, own consumer
    on_dir = out_dir / "on"
    on_dir.mkdir(parents=True, exist_ok=True)
    bout = on_dir / "bridge_clause.json"
    bproc = subprocess.run(
        [sys.executable, "-B", str(bridge.__file__), "clause",
         "--pack", pack, "--path", native["path"],
         "--heading", native["heading"],
         "--expected-manifest-sha256", expect_sha, "--out", str(bout)],
        capture_output=True, timeout=300)
    if bproc.returncode != 0:
        raise c.B0Error("BODY_RESOLVER_UNBOUND",
                        bproc.stderr.decode("utf-8", "replace")[:200])
    resolved = c.load_json(bout)[0]
    bridge_text = resolved["full_text"]
    bridge_sha = c.sha256_bytes(bridge_text.encode("utf-8"))
    on_served = on_dir / "served.md"
    on_served.write_text(
        _served_text(identity, resolved["path"], resolved["line_start"],
                     resolved["line_end"], resolved["clause"]["clause_id"],
                     bridge_sha, bridge_text, "guide_bridge_clause",
                     c.sha256_bytes(bout.read_bytes())),
        encoding="utf-8", newline="\n")
    on = _consume(on_served, on_dir, "on-bridge-" + str(os.getpid()),
                  identity)

    # original expected: the declared span in the frozen source re-reads to
    # the same text in both paths
    root = c.canonical_root(pack)
    srcp = c.resolve_inside(root, native["path"])
    srctext = c.read_bounded(srcp, native["path"]).decode("utf-8")
    src_lines = srctext.splitlines()
    span_text = "\n".join(
        src_lines[native["line_start"] - 1:native["line_end"]])
    span_heading = src_lines[native["line_start"] - 1].lstrip("# ").strip()

    compare = {
        "clause_id_equal": native["clause_id"] == resolved["clause"]["clause_id"],
        "path_equal": native["path"] == resolved["path"],
        "line_start_equal": native["line_start"] == resolved["line_start"],
        "line_end_equal": native["line_end"] == resolved["line_end"],
        "text_sha_equal": native_sha == bridge_sha,
        "negatives_equal": native["negatives"] == len(resolved["negatives"]),
        "api_row_equal": (off["used"].get("row_sha256")
                          == on["used"].get("row_sha256")),
    }

    # distinguishable wrong input: the same failure token on another API row
    wrong_text = _served_text(identity, native["path"], native["line_start"],
                              native["line_end"], native["clause_id"],
                              native_sha, native["text"],
                              "native_body_resolver",
                              c.sha256_bytes(probe.stdout)).replace(
        f"- api: {OP['api']}", "- api: inspect_package")
    wrong_served = off_dir / "served_wrong_pair.md"
    wrong_served.write_text(wrong_text, encoding="utf-8", newline="\n")
    wrong_dir = off_dir / "wrong_pair"
    wrong_dir.mkdir(parents=True, exist_ok=True)
    wrong = _consume(wrong_served, wrong_dir, "negative-wrong-pair", identity)

    oracle = {
        "source_span_matches_clause_text":
            native["text"] in span_text and bridge_text in span_text
            and span_heading == native["heading"]
            and off["used"].get("line_start") == native["line_start"]
            and on["used"].get("line_end") == native["line_end"],
        "no_cross_scope_or_cross_host_substitution":
            off["used"].get("subject") == identity["subject"]
            and on["used"].get("subject") == identity["subject"]
            and off["used"].get("scope") == identity["scope"]
            and on["used"].get("scope") == identity["scope"],
        "no_fake_receipt_or_release":
            all((x["receipt"] or {}).get("permission_state") == "NONE_GRANTED"
                and (x["receipt"] or {}).get("readback_verified") is True
                for x in (off, on)),
        "distinguishable_wrong_input_rejected":
            wrong["exit"] != 0 and not wrong["ok"],
    }
    return {
        "task": "resolve the same W1-API-01 clause and decide its API-table row by two independent product paths",
        "off_native_direct": {
            "clause_id": native["clause_id"],
            "line_start": native["line_start"],
            "line_end": native["line_end"],
            "text_sha256": native_sha,
            "negatives": native["negatives"],
            "served_sha256": c.sha256_file(off_served),
            "consumer_id": (off["receipt"] or {}).get("consumer_id"),
            "consumer_ok": off["ok"],
            "used_api": off["used"].get("api"),
            "row_sha256": off["used"].get("row_sha256"),
        },
        "on_guide_bridge": {
            "clause_id": resolved["clause"]["clause_id"],
            "line_start": resolved["line_start"],
            "line_end": resolved["line_end"],
            "text_sha256": bridge_sha,
            "negatives": len(resolved["negatives"]),
            "served_sha256": c.sha256_file(on_served),
            "consumer_id": (on["receipt"] or {}).get("consumer_id"),
            "consumer_ok": on["ok"],
            "used_api": on["used"].get("api"),
            "row_sha256": on["used"].get("row_sha256"),
        },
        "compare": compare,
        "oracle_observations": oracle,
        "wrong_pair_rejected": {
            "exit": wrong["exit"],
            "token": wrong["token"],
            "receipt": (wrong["receipt"] or {}),
        },
        "independent_consumers": (
            (off["receipt"] or {}).get("consumer_id")
            != (on["receipt"] or {}).get("consumer_id")
            and off["receipt"] is not None and on["receipt"] is not None),
        "pass": (all(compare.values()) and all(oracle.values())
                 and off["ok"] and on["ok"]),
    }


def effect_gate(capability: bool, grant: dict | None, target: Path,
                scratch_root: Path) -> dict:
    if not capability:
        return {"state": "NOT_ADMITTED", "reason": "capability OFF", "wrote": False}
    if not grant:
        return {"state": "NOT_ADMITTED", "reason": "no grant", "wrote": False}
    if grant.get("kind") != "TEST_FIXTURE_NOT_A_GRANT":
        return {"state": "FALSE_AUTHORITY", "wrote": False}
    if grant.get("scope") != "B0-TEST":
        return {"state": "SCOPE_MISMATCH", "reason": str(grant.get("scope")),
                "wrote": False}
    try:
        target.resolve().relative_to(scratch_root.resolve())
    except ValueError:
        return {"state": "PATH_OUTSIDE_ROOT", "wrote": False}
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = "B0 ON positive control\n"
    target.write_text(payload, encoding="utf-8", newline="\n")
    return {"state": "APPLIED_TEST_ONLY" if target.read_text(encoding="utf-8") == payload
            else "CONSUMER_UNVERIFIED",
            "wrote": True, "path": str(target),
            "readback": target.read_text(encoding="utf-8") == payload}


def run(pack: str, expect_sha: str, out_dir: str) -> dict:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    product = product_two_paths(pack, expect_sha, out / "product")
    cold = oi.cold_off_probe("B0_PROTECTED_EFFECT",
                             ["b0_forbidden_alpha", "b0_forbidden_beta"], timeout=60)
    pos = oi.positive_control("json", timeout=60)
    env_only = oi.env_flag_only_reject("FHS5_B0_EFFECT_ON")
    scratch = out / "scratch"
    scratch.mkdir(exist_ok=True)
    fixture = {"kind": "TEST_FIXTURE_NOT_A_GRANT", "scope": "B0-TEST",
               "issuer": "TEST"}
    controls = {
        "cold_off": {"cold_off": cold.get("cold_off"),
                     "leaked": cold.get("leaked")},
        "positive_control": {"imported": pos.get("imported"),
                             "state": pos.get("state")},
        "env_flag_only": env_only,
        "gate": {
            "off": effect_gate(False, fixture, scratch / "on.txt", scratch),
            "on_test_only": effect_gate(True, fixture, scratch / "on.txt", scratch),
            "real_scope": effect_gate(True, {**fixture, "scope": "W1-NF-01"},
                                      scratch / "real.txt", scratch),
            "canonical_target": effect_gate(True, fixture,
                                            Path(__file__).resolve(), scratch),
        },
    }
    controls_ok = (cold.get("cold_off") is True and pos.get("imported") is True
                   and env_only.get("rejected") is True
                   and controls["gate"]["off"]["state"] == "NOT_ADMITTED"
                   and controls["gate"]["on_test_only"]["state"] == "APPLIED_TEST_ONLY"
                   and controls["gate"]["real_scope"]["state"] == "SCOPE_MISMATCH"
                   and controls["gate"]["canonical_target"]["state"] == "PATH_OUTSIDE_ROOT")
    return c.receipt(
        "FHS5.PLP.B0.OffOn@2",
        action="two_product_paths_plus_controls",
        product_task=product,
        controls=controls,
        controls_meaning="isolation/OFF/ON only; the product POS is the two-path clause result",
        product_effect="NOT_ADMITTED",
        real_grant_present=False,
        verdict=("PASS_LOCAL" if product["pass"] and controls_ok else "PARTIAL"),
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", required=True)
    ap.add_argument("--expected-manifest-sha256", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        res = run(a.pack, a.expected_manifest_sha256, a.out_dir)
    except Exception as exc:  # noqa: BLE001
        c.emit({"result": "REJECT",
                "token": getattr(exc, "token", type(exc).__name__),
                "detail": str(exc)}, a.out)
        return 2
    c.emit(res, a.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
