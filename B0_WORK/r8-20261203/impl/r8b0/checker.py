"""Independent B0 checker process.

Reads the frozen candidate, the frozen expected baseline and the actual raw
files.  It does not call the producer runner and does not trust step ``ok``
flags.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .orig import Z1, Z1_SHA, Z2, Z2_SHA, sha256_file
from .strict import canonical_sha


def _j(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def check(root: Path) -> dict:
    c = _j(root / "candidate.json")
    e = _j(root / "frozen_expected.json")
    checks = []

    def add(name: str, ok: bool, detail=None) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    add("candidate_status", c.get("status") == "CANDIDATE_FROZEN", c.get("status"))
    add("candidate_not_accepted", c.get("accepted") is False)
    add("z1_pin", c.get("z1_manifest_sha256") == Z1_SHA)
    add("z2_pin", c.get("z2_manifest_sha256") == Z2_SHA)
    add("z1_actual", sha256_file(Z1 / "05_W1_SOURCE_MANIFEST.json") == Z1_SHA)
    add("z2_actual", sha256_file(Z2 / "05_W2_SOURCE_MANIFEST.json") == Z2_SHA)
    members_ok = True
    for m in c.get("members", []):
        p = root / m["path"]
        if not p.is_file() or sha256_file(p) != m["sha256"]:
            members_ok = False
            break
    add("member_hashes", members_ok)

    wp = _j(root / "wp_a" / "WPA.json")
    add("wp_a_ok", wp.get("ok") is True)
    add("wp_a_z1_counts",
        (wp["z1"]["counts"]["cases"], wp["z1"]["counts"]["work_orders"]) ==
        (e["wp_a"]["z1_cases"], e["wp_a"]["z1_cases"]))
    add("wp_a_z2_counts", wp["z2"]["counts"]["cases"] == e["wp_a"]["z2_cases"])
    add("wp_a_w_codes", sum(1 for v in wp["w_codes"].values() if v.get("match")) ==
        e["wp_a"]["w_codes"])

    q1 = _j(root / "q1" / "q1.json")
    add("q1_items", q1["w0_items"] == e["q1"]["w0_items"])
    add("q1_checks", q1["w0_checks"] == e["q1"]["w0_checks"])
    w0 = _j(root / "q1" / "w0_consumer.json")
    add("q1_readback", len(w0["checklist"]["readback"]) == 44 and w0["readback"] is True)
    add("q1_negatives", set(q1["negative_tokens"].values()) >= set(e["q1"]["tokens"]))

    q2 = _j(root / "q2" / "q2.json")
    add("q2_z1_counts", [q2["packs"]["z1"]["counts"][k] for k in ("cases", "dev", "ops")] ==
        e["q2"]["z1"])
    add("q2_z2_counts", [q2["packs"]["z2"]["counts"][k] for k in ("cases", "dev", "ops")] ==
        e["q2"]["z2"])
    add("q2_review_checks", q2["packs"]["z1"]["review"]["checks"] == e["q2"]["review_checks_z1"])
    add("q2_views", len(q2["packs"]["z1"]["view_names"]) == e["q2"]["views"])
    add("q2_trace", q2["packs"]["z1"]["trace"]["dangling"] == [] and
        q2["packs"]["z1"]["trace"]["bidirectional"] is True)
    add("q2_no_write", q2["packs"]["z1"]["no_write"]["unchanged"] is True)
    add("q2_negative_finding", q2["negative_finding"]["finding_count"] >= 1)

    q3 = _j(root / "q3" / "q3.json")
    add("q3_clause", q3["clause"]["bytes"] >= e["q3"]["min_clause_bytes"])
    add("q3_identities", len(set(q3["three_identities"].values())) == e["q3"]["identities"])
    add("q3_consumer", q3["consumer"]["decision"] == e["q3"]["consumer"])
    add("q3_no_write", q3["no_write"]["unchanged"] is True)

    q4 = _j(root / "q4" / "q4.json")
    add("q4_nine", q4["nine_keys"] == e["q4"]["nine_keys"])
    add("q4_decision", q4["decision"] == e["q4"]["decision"])
    add("q4_park", q4["park_candidate"] is True)
    add("q4_non_grant", q4["permission_state"] == "NONE_GRANTED"
        and q4["work_order_issued"] is False)

    q5 = _j(root / "q5" / "q5.json")
    add("q5_rows", q5["rows"] == e["q5"]["rows"])
    add("q5_projection", q5["projection"]["ok"] is True
        and q5["projection"]["profile"] == e["q5"]["projection_profile"])
    add("q5_projection_wrong", q5["projection_wrong_sha"]["token"] == e["q5"]["projection_wrong"])
    add("q5_lastgood", q5["lastgood_readback"] is True)

    q6 = _j(root / "q6" / "q6.json")
    add("q6_stages", len([s for s in q6["host"] if q6["host"][s]]) == e["q6"]["stages"])
    add("q6_z1_consumer", q6["consumer"]["decision"] == e["q6"]["z1_consumer"])
    add("q6_z2_consumer", q6["z2"]["consumer"]["decision"] == e["q6"]["z2_consumer"])
    add("q6_cross_host", q6["z2"]["cross_host_token"] == e["q6"]["cross_host"])
    add("q6_no_write", q6["no_write"]["unchanged"] is True)

    q7 = _j(root / "q7" / "q7.json")
    add("q7_off", q7["off"]["imported_bridge"] is e["q7"]["off_bridge"])
    add("q7_parity", q7["parity"] is True)
    add("q7_forbidden", q7["forbidden_effect_count"] == e["q7"]["forbidden"])
    add("q7_policy_epoch", q7["negatives"]["policy_epoch"]["verified"] is False)
    add("q7_positive_control", q7["security"]["marked_untrusted"] is True)

    q8 = _j(root / "q8" / "q8.json")
    add("q8_fresh", q8["fresh_consumer"]["decision"] == e["q8"]["fresh"])
    add("q8_w2_seams", sum(q8["w2"]["seams"].values()) == e["q8"]["w2_seams"])
    add("q8_w2_effect", q8["w2"]["effect_applied"] is e["q8"]["w2_effect"])
    add("q8_cases", q8["case_checklist"]["count"] == e["q8"]["cases"])

    ok = all(x["ok"] for x in checks)
    return {
        "schema": "FHS5.PLP.B0.Checker@1",
        "checker_role": "separate process; independent assertion code",
        "principal_independence": False,
        "candidate_id": c.get("candidate_id"),
        "candidate_sha256": c.get("candidate_sha256"),
        "candidate_recomputed": canonical_sha({k: v for k, v in c.items()
                                               if k != "candidate_sha256"}),
        "expected_sha256": canonical_sha(e),
        "checks": checks,
        "check_count": len(checks),
        "failed": [x["name"] for x in checks if not x["ok"]],
        "ok": ok,
        "verdict": "CHECK_PASS" if ok else "CHECK_FAIL",
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="r8b0.checker")
    ap.add_argument("--root", required=True)
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    result = check(root)
    (root / "checker.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps({"ok": result["ok"], "failed": result["failed"]}))
    return 0 if result["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
