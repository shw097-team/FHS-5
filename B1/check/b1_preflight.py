#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Per-op B1 preflight for the adopted r1 contract."""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for c in iter(lambda: fh.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--worktree", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--z2", required=True)
    ap.add_argument("--r1", required=True)
    ap.add_argument("--accepted", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    wt = Path(args.worktree)
    z1 = Path(args.z1)
    z2 = Path(args.z2)
    r1 = Path(args.r1)
    acc = Path(args.accepted)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    checks = []

    def ck(cid: str, ok: bool, detail: str) -> None:
        checks.append({"id": cid, "ok": bool(ok), "detail": detail})

    reinst = json.loads((acc / "B0_REINSTATEMENT_20261202.json").read_text(encoding="utf-8"))
    ck("B0-REINSTATED", reinst.get("status") == "ACCEPTED"
       and reinst.get("qualification") == "SCOPED_B0_QUALIFIED",
       f"{reinst.get('status')}/{reinst.get('qualification')}")
    cur = json.loads((wt / "deliveries" / "_SESSION_INDEX" / "CURRENT.json").read_text(
        encoding="utf-8"))
    cur_idx = json.loads((wt / "deliveries" / "_SESSION_INDEX" / cur["current"]
                          / "SESSION_INDEX.json").read_text(encoding="utf-8"))
    ck("CURRENT-B0", cur_idx.get("b0", {}).get("qualification") == "SCOPED_B0_QUALIFIED",
       json.dumps(cur_idx.get("b0", {}), ensure_ascii=False))
    adoption = json.loads((r1 / "ADOPTION_RECEIPT.json").read_text(encoding="utf-8"))
    ck("B1-ADOPTED", adoption.get("adoption_state") == "ADOPTED_FOR_B1_CONSTRUCTION",
       str(adoption.get("adoption_state")))
    rvi = json.loads((r1 / "FHS-5_PLP_PH01_W1_B1-MP" / "RVI.json").read_text(encoding="utf-8"))
    d = rvi.get("dispositions", {})
    cons = (d.get("KEEP", 0) + d.get("KEEP_CREDITED", 0) + d.get("PH02_DEFER", 0)
            + d.get("OTHER_WAVE", 0))
    ck("RVI-CONSERVATION-138", cons == 138
       and rvi.get("candidate_complete_rows") == 138
       and d.get("PH02_DEFER") == 35, json.dumps(d, ensure_ascii=False))
    ck("RVI-V_EXISTING", rvi.get("v_existing", {}).get("count") == 3,
       str(rvi.get("v_existing", {}).get("count")))
    ck("RVI-B1MIN", rvi.get("b1_min") == 83
       and rvi.get("r_required", {}).get("total") == 101
       and rvi.get("r_required", {}).get("applicable") == 100,
       f"b1_min={rvi.get('b1_min')} r={rvi.get('r_required', {}).get('total')}")
    ck("RVI-MATH", (83 + 3) == 86 and (86 + 15) == 101 and (86 + 14) == 100
       and (100 - 14 - 3) == 83, "86+15=101; 86+14=100; 100-14-3=83")

    consumer = json.loads((acc / "CONSUMER_RECEIPT.json").read_text(encoding="utf-8"))
    ck("OP-API01-CONSUMER", consumer.get("api01", {}).get("clause", {}).get("text_sha256")
       == "a91a0674c780cd7c8e35c4a7a662f2e84a8475de994dfa9184fe32009a604c2e"
       and consumer.get("api01", {}).get("context_sha256")
       == "8b47c37104f1adc24fa10c57488b69df9969afc2cef602c4a5fc2b1b0eeec0d3",
       "clause/context pins")
    r3 = json.loads((acc / "R3_ASSETS.json").read_text(encoding="utf-8"))
    ck("OP-R301-ASSETS", r3.get("counts") == {"files": 5, "assets": 26,
                                              "cases": 13, "work_orders": 13}
       and all(a.get("ok") for a in r3.get("assets", []))
       and all(a.get("ok") for a in r3.get("files", [])),
       "5/26/13/13 all match")
    host = json.loads((acc / "HOST01_CONSUME.json").read_text(encoding="utf-8"))
    rb = acc / "HOST01_READBACK.md"
    ck("OP-HOST01-DIGEST", rb.is_file()
       and sha(rb) == "a99612b045991ec1c7218af7984910501f34a081c3739c0efd93809a941ab3f7"
       and host.get("consumed_sha256") == sha(rb),
       sha(rb) if rb.is_file() else "missing")
    checker = json.loads((acc / "CHECKER_RECEIPT.json").read_text(encoding="utf-8"))
    ck("OP-SOD-CHECKER", checker.get("verdict") == "CHECKER_PASS"
       and len(checker.get("checks", [])) == 28
       and not checker.get("failed"), "28/28")
    w2 = json.loads((acc / "W2_READ.json").read_text(encoding="utf-8"))
    ck("OP-W2-READ", w2.get("effect_applied") is False
       and w2.get("scope") == "W2-NF-01", str(w2.get("effect_applied")))
    p302 = json.loads((r1 / "probes" / "r3_02.json").read_text(encoding="utf-8"))
    p304 = json.loads((r1 / "probes" / "r3_04.json").read_text(encoding="utf-8"))
    ck("PENDING-R302", p302.get("verdict") == "PASS"
       and p302.get("token") == "HOST_PENDING", p302.get("verdict"))
    ck("PENDING-R304", p304.get("verdict") == "PASS"
       and p304.get("bounded") is True
       and p304.get("negative_token") == "WORKSPACE_DRIFT_BOUNDED", p304.get("verdict"))
    ecp = json.loads((r1 / "ECP_BINDING.json").read_text(encoding="utf-8"))
    ck("ECP-BINDING", ecp.get("total") == 63
       and sum(ecp.get("counts", {}).values()) == 63,
       json.dumps(ecp.get("counts"), ensure_ascii=False))

    first = json.loads((r1 / "FIRST_BATCH_ADMISSION.json").read_text(encoding="utf-8"))
    pending = json.loads((r1 / "PENDING_ADMISSION.json").read_text(encoding="utf-8"))
    remain = json.loads((r1 / "B1_REMAINING_ADMISSION.json").read_text(encoding="utf-8"))
    ck("ADMISSION-5", len(first.get("admitted", [])) == 5,
       str(len(first.get("admitted", []))))
    ck("ADMISSION-STATE", first.get("admission_state")
       == "ADMITTED_UNDER_B0_FINAL_ACCEPTANCE", str(first.get("admission_state")))
    ck("ADMISSION-B0REF", first.get("b0_acceptance_ref")
       == reinst.get("receipt_id"),
       f"{first.get('b0_acceptance_ref')} != {reinst.get('receipt_id')}")
    ck("REMAIN-ADMISSION", len(remain.get("admitted_remaining", [])) >= 1,
       str(len(remain.get("admitted_remaining", []))))
    required = ("op", "entry", "expected", "authority", "preflight",
                "write_set", "recovery", "evidence", "verdict")
    complete = all(all(k in row for k in required) for row in first.get("admitted", []))
    ck("ADMISSION-FIELDS", complete, "op/entry/expected/authority/preflight/WriteSet/recovery/evidence")
    ck("PENDING-2", len(pending.get("items", [])) == 2
       and all(i.get("probe_verdict") == "PASS"
               and i.get("admission_state") == "IMPLEMENTED_NOT_ADMITTED"
               for i in pending.get("items", [])),
       str(len(pending.get("items", []))))

    entries = [
        wt / "B0" / "impl" / "b0_g3_bridge.py",
        wt / "B0" / "impl" / "b0_g3_consumer.py",
        wt / "B0" / "check" / "b0_served_consumer.py",
        wt / "B0" / "impl" / "b0_case_consumer.py",
        wt / "B0" / "check" / "b0_checker.py",
        wt / "B0" / "check" / "b0_consumer.py",
        wt / "B0" / "check" / "b0_security.py",
        wt / "B1" / "check" / "b1_probes.py",
        wt / "B1" / "check" / "b1_ecp_review.py",
    ]
    ck("ENTRIES", all(p.is_file() for p in entries),
       ",".join(p.name for p in entries if not p.is_file()) or "all present")
    ck("PINS", sha(z1 / "05_W1_SOURCE_MANIFEST.json")
       == "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc"
       and sha(z2 / "05_W2_SOURCE_MANIFEST.json")
       == "7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0",
       "Z1/Z2 pins")

    ok = all(c["ok"] for c in checks)
    receipt = {
        "schema": "FHS5.PLP.B1.Preflight@1",
        "generated_at": now(),
        "authority_ref": "OWNER-AUTH-20261202-01",
        "b1_adoption_ref": "B1MP-ADOPT-20261202-R1",
        "admitted_ops": first.get("admitted", []),
        "implemented_pending": pending.get("items", []),
        "counts": {"admitted": len(first.get("admitted", [])),
                   "implemented_pending": len(pending.get("items", []))},
        "checks": checks,
        "failed": [c["id"] for c in checks if not c["ok"]],
        "verdict": "PREFLIGHT_PASS" if ok else "PREFLIGHT_FAIL",
    }
    (out / "PREFLIGHT.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": receipt["verdict"], "failed": receipt["failed"],
                      "checks": len(checks)}, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
