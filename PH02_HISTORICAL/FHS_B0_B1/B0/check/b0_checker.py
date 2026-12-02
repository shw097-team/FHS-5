#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Functional B0 checker (process-separated; not a producer self-check)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload", required=True)
    ap.add_argument("--payload-sha", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--z2", required=True)
    ap.add_argument("--worktree", required=True)
    ap.add_argument("--consumer", required=True)
    ap.add_argument("--security", required=True)
    ap.add_argument("--case-summary", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    payload = Path(args.payload)
    z1 = Path(args.z1)
    z2 = Path(args.z2)
    wt = Path(args.worktree)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    consumer = json.loads(Path(args.consumer).read_text(encoding="utf-8"))
    security = json.loads(Path(args.security).read_text(encoding="utf-8"))
    checks = []

    def check(cid: str, ok: bool, detail: str, evidence: str = "") -> None:
        checks.append({"id": cid, "ok": bool(ok), "detail": detail,
                       "evidence": evidence})

    # 1. Payload identity.
    man_path = payload / "PAYLOAD_MANIFEST.json"
    man = json.loads(man_path.read_text(encoding="utf-8"))
    check("B0-PAYLOAD-PIN", sha_file(man_path) == args.payload_sha,
          sha_file(man_path), "B0_PAYLOAD/PAYLOAD_MANIFEST.json")
    members = man.get("members") or []
    member_ok = man.get("member_count") == len(members) == 68
    for m in members:
        p = payload / m["path"]
        if not p.is_file() or p.stat().st_size != m["bytes"] or sha_file(p) != m["sha256"]:
            member_ok = False
            break
    check("B0-PAYLOAD-MEMBERS", member_ok, f"{len(members)} members", "PAYLOAD_MANIFEST.json")

    # 2. Reuse chain: r2 -> r5 -> r6.
    r2 = wt / "deliveries/FHS-5_PLP_PH01_W1_B0-CONSTRUCTION/r2-final-20261201T0242Z/B0_PAYLOAD"
    r5 = wt / "deliveries/FHS-5_PLP_PH01_W1_B0-CONSTRUCTION/r5-final-20261201T0520Z/B0_PAYLOAD"
    check("B0-REUSE-R2", sha_file(r2 / "PAYLOAD_MANIFEST.json")
          == "654d76d2c5a898f8cd6bb97631164f8e3521bb77f39edb24c580216b4ffc38da",
          sha_file(r2 / "PAYLOAD_MANIFEST.json"), str(r2))
    check("B0-REUSE-R5", sha_file(r5 / "PAYLOAD_MANIFEST.json")
          == "c751e76c3cb236004ffcb3fa2b224f9a68212418ff63b221485852d71b21fbda",
          sha_file(r5 / "PAYLOAD_MANIFEST.json"), str(r5))
    reuse = json.loads((payload / "run" / "reuse_record.json").read_text(encoding="utf-8"))
    check("B0-REUSE-VERDICT", reuse.get("verdict") == "REUSE_VERIFIED",
          reuse.get("verdict"), "run/reuse_record.json")
    raw_ok = True
    raw_detail = []
    for i in range(1, 6):
        p = r2 / "run" / f"q{i}" / f"q{i}_result.json"
        if not p.is_file():
            raw_ok = False
            raw_detail.append(f"q{i}=MISSING")
            continue
        row = json.loads(p.read_text(encoding="utf-8"))
        raw_detail.append(f"q{i}={row.get('verdict')}")
        raw_ok = raw_ok and row.get("verdict") == "PASS"
    check("B0-REUSE-RAW-Q1Q5", raw_ok, ",".join(raw_detail), str(r2))
    q = json.loads((payload.parent / "Q_ROLLUP.json").read_text(encoding="utf-8")) \
        if (payload.parent / "Q_ROLLUP.json").is_file() else {}
    q_ok = all(q.get(k, {}).get("verdict", "").startswith(("PASS", "REALIZATION"))
               for k in ("Q1", "Q2", "Q4", "Q5"))
    check("B0-REUSE-Q1Q2Q4Q5", q_ok,
          ",".join(f"{k}={q.get(k, {}).get('verdict')}" for k in ("Q1", "Q2", "Q4", "Q5")),
          "Q_ROLLUP.json")

    # 3. Fresh consumer: API01.
    api = consumer.get("api01") or {}
    check("B0-API01-SPAN", api.get("clause", {}).get("line_start") == 321
          and api.get("clause", {}).get("line_end") == 335
          and api.get("clause", {}).get("text_sha256")
          == "a91a0674c780cd7c8e35c4a7a662f2e84a8475de994dfa9184fe32009a604c2e",
          json.dumps(api.get("clause"), ensure_ascii=False), "consumer_receipt.api01")
    check("B0-API01-FOUR", api.get("apis_called") == ["inspect_package", "explain_slice",
                                                      "render_agent_context", "compare_context"],
          str(api.get("apis_called")), "consumer_receipt.api01")
    check("B0-API01-CONTEXT", api.get("context_sha256")
          == "8b47c37104f1adc24fa10c57488b69df9969afc2cef602c4a5fc2b1b0eeec0d3"
          and api.get("context_bytes") == 130603,
          f"{api.get('context_sha256')} / {api.get('context_bytes')}",
          "consumer_receipt.api01")
    three = api.get("three_identities") or {}
    check("B0-API01-THREE-IDENTITY",
          all(three.get(k) for k in ("source_set_sha256",
                                     "manifest_identity_sha256",
                                     "context_identity_sha256")),
          json.dumps(three, ensure_ascii=False), "consumer_receipt.api01")
    check("B0-API01-NO-WRITE",
          api.get("pack_digest_before") == api.get("pack_digest_after")
          and api.get("wrote_bytes") == 0,
          f"{api.get('pack_digest_before')}->{api.get('pack_digest_after')}",
          "consumer_receipt.api01")
    check("B0-API01-NONGRANT", api.get("permission_state") == "NONE_GRANTED"
          and api.get("injection_executed") is False,
          f"{api.get('permission_state')} / {api.get('injection_executed')}",
          "consumer_receipt.api01")
    check("B0-API01-PARENT-NEG-EXC",
          api.get("clause", {}).get("has_parent") is True
          and api.get("clause", {}).get("negatives", 0) >= 8
          and api.get("clause", {}).get("exceptions", 0) >= 1,
          json.dumps(api.get("clause"), ensure_ascii=False), "consumer_receipt.api01")

    # 4. R3-01.
    r3 = consumer.get("r3_01") or {}
    check("B0-R3-COUNT", r3.get("counts") == {"files": 5, "assets": 26,
                                              "cases": 13, "work_orders": 13},
          json.dumps(r3.get("counts")), "consumer_receipt.r3_01")
    check("B0-R3-ASSETS", r3.get("files_all_match") is True
          and r3.get("assets_all_match") is True and r3.get("asset_count") == 26,
          f"files={r3.get('files_all_match')} assets={r3.get('assets_all_match')}",
          "consumer_receipt.r3_01")
    check("B0-R3-IDENTITY", r3.get("identity") ==
          "FHS-5_PLP/W1|W1-NF-01|GENERIC_CODEX_NATIVE_FIRST",
          str(r3.get("identity")), "consumer_receipt.r3_01")

    # 5. HOST-01.
    host = consumer.get("host01") or {}
    stages = host.get("stages_observed") or []
    check("B0-HOST-SEVEN", stages == ["Selected", "Loaded", "Installed", "Bound",
                                      "Invoked", "ActualServed", "Consumed"],
          ",".join(stages), "consumer_receipt.host01")
    expected_neg = {"failed_invoke": "BODY_RESOLVER_UNBOUND",
                    "stale_served": "SERVED_STALE",
                    "wrong_digest_consumer": "CONSUMER_UNVERIFIED",
                    "skill_as_loaded": "HOST_PENDING",
                    "stage_out_of_order": "HOST_ABI_DRIFT",
                    "cross_host": "HOST_ABI_DRIFT"}
    check("B0-HOST-NEG", all((host.get("negatives") or {}).get(k) == v
                             for k, v in expected_neg.items()),
          json.dumps(host.get("negatives"), ensure_ascii=False), "consumer_receipt.host01")
    readback = out / "host01_readback_check.md"
    check("B0-HOST-CONSUMED", bool(host.get("consumer_id"))
          and bool(host.get("consumed_sha256"))
          and bool(host.get("readback_at"))
          and host.get("readback_verified") is True,
          f"{host.get('consumer_id')} {host.get('consumed_sha256')}",
          "consumer_receipt.host01")

    # 6. W2 READ only.
    w2 = consumer.get("w2_read") or {}
    check("B0-W2-READ", w2.get("effect_applied") is False
          and (w2.get("selected_work_order") or {}).get("scope") == "W2-NF-01",
          f"effect={w2.get('effect_applied')}", "consumer_receipt.w2_read")

    # 7. Security probe.
    check("B0-SECURITY-ALL", security.get("all_ok") is True
          and security.get("canonical_unchanged") is True,
          json.dumps({k: v.get("ok") for k, v in
                      (security.get("controls") or {}).items()}, ensure_ascii=False),
          "security_probe.json")

    # 8. c7 OFF/ON product + observer.
    offon = json.loads((payload / "run" / "c7" / "off_on.json").read_text(encoding="utf-8"))
    obs = json.loads((payload / "run" / "c7" / "observer.json").read_text(encoding="utf-8"))
    check("B0-C7-PRODUCT", offon.get("product_task", {}).get("pass") is True
          and offon.get("product_task", {}).get("independent_consumers") is True
          and offon.get("product_task", {}).get("wrong_pair_rejected", {}).get("token")
          == "CONSUMER_UNVERIFIED",
          json.dumps(offon.get("product_task", {}).get("compare"), ensure_ascii=False),
          "run/c7/off_on.json")
    check("B0-C7-OBSERVER", obs.get("verdict") == "PASS"
          and obs.get("canonical_all_unchanged") is True
          and obs.get("detected_change") is True,
          obs.get("verdict"), "run/c7/observer.json")
    gate = (offon.get("controls") or {}).get("gate") or {}
    check("B0-C7-GATE", gate.get("off", {}).get("wrote") is False
          and gate.get("on_test_only", {}).get("wrote") is True
          and gate.get("on_test_only", {}).get("readback") is True
          and gate.get("real_scope", {}).get("wrote") is False
          and gate.get("canonical_target", {}).get("wrote") is False,
          json.dumps(gate, ensure_ascii=False), "run/c7/off_on.json")

    # 9. Fresh B1 readback (subprocess, exact pin).
    rb_out = out / "b1_readback.json"
    cmd = [sys.executable, "-B", str(payload / "code" / "check" / "b0_b1_readback.py"),
           "read", "--payload-root", str(payload),
           "--expect-manifest-sha256", args.payload_sha,
           "--expect-subject", "FHS-5_PLP/W1",
           "--expect-scope", "W1-NF-01",
           "--allowed-root", str(wt.parent.parent),
           "--z1", str(z1), "--z2", str(z2),
           "--b0-root", str(wt.parent.parent / "deliveries/FHS-5_PLP_PH01_W1_B0-MP/r2-adopted-20261130/FHS-5_PLP_PH01_W1_B0-MP"),
           "--out", str(rb_out)]
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    rb = subprocess.run(cmd, capture_output=True, env=env)
    rb_obj = json.loads(rb_out.read_text(encoding="utf-8")) if rb_out.is_file() else {}
    check("B0-B1-READBACK", rb.returncode == 0
          and rb_obj.get("verified") is True
          and rb_obj.get("member_count") == 68
          and rb_obj.get("set_algebra", {}).get("remaining_count") == 113
          and rb_obj.get("set_algebra", {}).get("V_B0_count") == 15,
          f"rc={rb.returncode} verified={rb_obj.get('verified')} remaining="
          f"{rb_obj.get('set_algebra', {}).get('remaining_count')} "
          f"err={rb.stderr.decode('utf-8', 'replace')[-200:]}",
          "b1_readback.json")
    counter = rb_obj.get("counter_tests") or []
    check("B0-B1-COUNTER", len(counter) == 8 and all(c.get("pass") is True for c in counter),
          f"{sum(1 for c in counter if c.get('pass'))}/{len(counter)}",
          "b1_readback.json")

    # 10. Case runner raw (fresh process; 8 PASS + 2 realization, no FAIL).
    runner = json.loads(Path(args.case_summary).read_text(encoding="utf-8")) \
        if Path(args.case_summary).is_file() else {}
    counts = runner.get("counts") or {}
    check("B0-CASE-RUNNER", counts.get("fail") == 0 and counts.get("pass") == 8
          and counts.get("realization_pass") == 2,
          json.dumps(counts), "case_runner_summary.json")

    all_ok = all(c["ok"] for c in checks)
    receipt = {
        "schema": "FHS5.PLP.B0.CheckerReceipt@1",
        "checker_id": "functional-checker-process-20261202T1",
        "checker_kind": "process_separated_functional_checker",
        "independence_note": "separate process and assertion code; not a distinct "
                             "human principal; no producer self-signature",
        "generated_at": utc_now(),
        "candidate": {
            "payload": str(payload),
            "payload_manifest_sha256": args.payload_sha,
            "z1_manifest_sha256": sha_file(z1 / "05_W1_SOURCE_MANIFEST.json"),
            "z2_manifest_sha256": sha_file(z2 / "05_W2_SOURCE_MANIFEST.json"),
        },
        "checks": checks,
        "failed": [c["id"] for c in checks if not c["ok"]],
        "verdict": "CHECKER_PASS" if all_ok else "CHECKER_FAIL",
    }
    (out / "checker_receipt.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": receipt["verdict"],
                      "failed": receipt["failed"],
                      "checks": len(checks)}, ensure_ascii=False))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
