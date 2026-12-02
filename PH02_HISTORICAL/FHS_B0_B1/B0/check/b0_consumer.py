#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fresh-process B0 consumer for the r6 candidate.

This process is not the producer acceptance writer.  It reads the frozen
payload, uses the real W1 APIs, and records what it actually used.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fail(token: str, detail: str = "") -> None:
    raise SystemExit(json.dumps({"verdict": "FAIL", "token": token,
                                 "detail": detail}, ensure_ascii=False))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload", required=True)
    ap.add_argument("--payload-sha", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--z2", required=True)
    ap.add_argument("--worktree", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--consumer-id", required=True)
    args = ap.parse_args()

    payload = Path(args.payload)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    z1 = Path(args.z1)
    z2 = Path(args.z2)
    wt = Path(args.worktree)
    z1_sha = sha_file(z1 / "05_W1_SOURCE_MANIFEST.json")
    z2_sha = sha_file(z2 / "05_W2_SOURCE_MANIFEST.json")

    man_path = payload / "PAYLOAD_MANIFEST.json"
    if sha_file(man_path) != args.payload_sha:
        fail("PAYLOAD_PIN_MISMATCH", sha_file(man_path))
    man = json.loads(man_path.read_text(encoding="utf-8"))
    members = man.get("members") or []
    if man.get("member_count") != len(members):
        fail("MEMBER_COUNT")
    for m in members:
        p = payload / m["path"]
        if not p.is_file() or p.stat().st_size != m["bytes"] or sha_file(p) != m["sha256"]:
            fail("MEMBER_DIGEST", m["path"])

    sys.path[:0] = [
        str(payload / "code" / "impl"),
        str(payload / "code" / "check"),
        str(wt / "W1" / "impl"),
        str(wt / "G3_20261127" / "lib"),
    ]
    import b0_common as c  # noqa: E402
    import b0_g3_bridge as bridge  # noqa: E402
    import b0_case_consumer as cc  # noqa: E402
    import g3pack  # noqa: E402

    pack_before = c.digest_dir(str(z1))
    verified = g3pack.verify_pack(str(z1), z1_sha)
    if not verified["ok"]:
        fail("SOURCE_INTEGRITY_FAILED", ",".join(verified["errors"]))

    # --- W1-API-01: four APIs on one frozen clause ---------------------
    inspect = bridge.inspect_package(str(z1), z1_sha)
    explain = bridge.explain_slice(str(z1), "all", None, z1_sha)
    target = [s for s in explain["sections"]
              if s["path"] == "00_W1_PI_PD.md"
              and s["line_start"] == 321 and s["line_end"] == 335]
    if len(target) != 1:
        fail("CLAUSE_SPAN_UNBOUND", str(len(target)))
    clause = target[0]
    ctx = bridge.render_agent_context(explain, "Codex", "W1-NF-01")
    compare = bridge.compare_context(inspect, inspect)
    (out / "api01_context.md").write_text(ctx["context_utf8"], encoding="utf-8",
                                          newline="\n")
    (out / "api01_clause.json").write_text(
        json.dumps(clause, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "api01_explain_refs.json").write_text(
        json.dumps(explain["clause_refs"], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
    pack_after_api = c.digest_dir(str(z1))

    # --- W1-R3-01: pack identity / assets / cases / work orders --------
    man05 = json.loads((z1 / "05_W1_SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
    asset_rows = []
    for a in man05.get("assets") or []:
        p = z1 / a["path"]
        ok = p.is_file() and p.stat().st_size == a["bytes"] and sha_file(p) == a["sha256"]
        asset_rows.append({"path": a["path"], "ok": ok,
                           "sha256": sha_file(p) if p.is_file() else None,
                           "role": a.get("role")})
    file_rows = []
    for f in inspect["file_refs"]:
        p = z1 / f["path"]
        ok = p.is_file() and p.stat().st_size == f["bytes"] and sha_file(p) == f["sha256"]
        file_rows.append({"path": f["path"], "ok": ok, "sha256": f["sha256"]})
    ident = inspect
    three = {
        "source_set_sha256": inspect["digest_domains"]["source_set_sha256"],
        "manifest_identity_sha256": inspect["digest_domains"]["manifest_identity_sha256"],
        "context_identity_sha256": ctx["context_sha256"],
    }
    (out / "r3_assets.json").write_text(
        json.dumps({"assets": asset_rows, "files": file_rows,
                    "counts": inspect["counts"],
                    "case_count": man05.get("case_count"),
                    "work_orders": len(man05.get("work_orders") or []),
                    "three_identities": three}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")

    # --- W1-HOST-01: fresh consume of the served CODEX context ---------
    stages = json.loads((payload / "run" / "c6" / "host_stages.json").read_text(encoding="utf-8"))
    served = payload / "run" / "c6" / "served" / "context.md"
    served_sha = sha_file(served)
    if served_sha != stages["served"]["sha256"]:
        fail("SERVED_PIN_MISMATCH", served_sha)
    import os
    import subprocess
    cmd = [
        sys.executable, "-B",
        str(payload / "code" / "check" / "b0_served_consumer.py"),
        "--served", str(served),
        "--out-dir", str(out / "host01"),
        "--consumer-id", args.consumer_id,
        "--expected-served-sha", served_sha,
        "--expect-subject", "FHS-5_PLP/W1",
        "--expect-scope", "W1-NF-01",
    ]
    child_env = dict(os.environ)
    child_env["PYTHONIOENCODING"] = "utf-8"
    cp = subprocess.run(cmd, capture_output=True, env=child_env)
    if cp.returncode != 0:
        fail("SERVED_CONSUMER_FAILED",
             cp.stdout.decode("utf-8", "replace")[-800:]
             + cp.stderr.decode("utf-8", "replace")[-800:])
    host_receipt = json.loads(cp.stdout.decode("utf-8"))
    readback = Path(host_receipt["readback_path"])
    if not readback.is_file():
        fail("READBACK_MISSING", str(readback))
    readback_sha = sha_file(readback)
    if readback_sha != host_receipt["readback_sha256"]:
        fail("READBACK_SHA_MISMATCH", readback_sha)
    if host_receipt["consumed_sha256"] != readback_sha:
        fail("CONSUMED_SHA_MISMATCH", host_receipt["consumed_sha256"])
    host_receipt["readback_at"] = utc_now()
    (out / "host01_consume.json").write_text(
        json.dumps(host_receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # --- W2-DELTA-01: READ only ----------------------------------------
    w2 = cc.w2_read(str(z2), "W2-NF-01", z2_sha)
    if w2.get("effect_applied") is not False:
        fail("W2_EFFECT_APPLIED")
    (out / "w2_read.json").write_text(
        json.dumps(w2, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    pack_after = c.digest_dir(str(z1))
    if pack_before["sha256"] != pack_after["sha256"] or pack_before["sha256"] != pack_after_api["sha256"]:
        fail("SOURCE_MUTATION", pack_before["sha256"] + "->" + pack_after["sha256"])

    receipt = {
        "schema": "FHS5.PLP.B0.FreshConsumer@1",
        "consumer_id": args.consumer_id,
        "consumer_kind": "fresh_process_functional_consumer",
        "generated_at": utc_now(),
        "payload": str(payload),
        "payload_manifest_sha256": args.payload_sha,
        "z1_manifest_sha256": z1_sha,
        "z2_manifest_sha256": z2_sha,
        "api01": {
            "case_id": "W1-API-01",
            "apis_called": ["inspect_package", "explain_slice",
                            "render_agent_context", "compare_context"],
            "clause": {
                "clause_id": clause["clause_id"],
                "path": clause["path"],
                "heading": clause["heading"],
                "line_start": clause["line_start"],
                "line_end": clause["line_end"],
                "text_sha256": clause["text_sha256"],
                "is_heading_only": clause["is_heading_only"],
                "has_parent": clause["parent"] is not None,
                "children": len(clause["children"]),
                "negatives": len(clause["negatives"]),
                "exceptions": len(clause["exceptions"]),
            },
            "explain_sections": len(explain["sections"]),
            "span_checked": explain["span_checked"],
            "context_sha256": ctx["context_sha256"],
            "context_bytes": len(ctx["context_utf8"].encode("utf-8")),
            "permission_state": ctx["permission_state"],
            "injection_executed": ctx["injection_executed"],
            "compare_state": compare.get("state"),
            "three_identities": three,
            "pack_digest_before": pack_before["sha256"],
            "pack_digest_after": pack_after["sha256"],
            "wrote_bytes": 0,
        },
        "r3_01": {
            "case_id": "W1-R3-01",
            "counts": inspect["counts"],
            "case_count": man05.get("case_count"),
            "work_orders": len(man05.get("work_orders") or []),
            "files_all_match": all(r["ok"] for r in file_rows),
            "assets_all_match": all(r["ok"] for r in asset_rows),
            "asset_count": len(asset_rows),
            "identity": ident["subject_id"] + "|" + ident["scope"] + "|" + ident["profile"],
            "three_identities": three,
        },
        "host01": {
            "case_id": "W1-HOST-01",
            "host": stages["host"],
            "stages_observed": stages["stages_observed"],
            "negatives": {k: v.get("token") for k, v in (stages.get("negatives") or {}).items()},
            "consumer_id": host_receipt["consumer_id"],
            "served_sha256": served_sha,
            "consumed_sha256": host_receipt["consumed_sha256"],
            "readback_at": host_receipt["readback_at"],
            "readback_verified": host_receipt["readback_verified"],
        },
        "w2_read": {
            "target": w2.get("target"),
            "scope": w2.get("scope"),
            "effect_applied": w2.get("effect_applied"),
            "used_fields": w2.get("used_fields"),
            "typed_missing": w2.get("typed_missing"),
            "selected_work_order": w2.get("selected_work_order"),
        },
        "verdict": "CONSUMER_USED",
    }
    (out / "consumer_receipt.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": receipt["verdict"],
                      "consumer_id": args.consumer_id,
                      "context_sha256": ctx["context_sha256"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
