"""Guide: two modes, nine keys, two real periods, bounded advice."""
from __future__ import annotations

from typing import Callable

from .errors import fail
from .pack import Pack
from .strict import canonical_sha, sha256_bytes, sha256_file

NINE_KEYS = (
    "subject",
    "scope",
    "source_sha",
    "repo_head",
    "host_id",
    "policy_epoch",
    "oracle_sha",
    "world_raw_sha",
    "first_fail",
)


def receive_package(pack: Pack, repo_head: str = "", host_id: str = "local") -> dict:
    cases = pack.manifest.get("cases", [])
    oracle_sha = (
        sha256_file(pack.root / cases[0]["oracle"]) if cases and cases[0].get("oracle") else "UNBOUND"
    )
    keys = {
        "subject": pack.subject,
        "scope": pack.scope,
        "source_sha": pack.manifest_sha256,
        "repo_head": repo_head or "UNBOUND",
        "host_id": host_id,
        "policy_epoch": "2026-12-03",
        "oracle_sha": oracle_sha or "UNBOUND",
        "world_raw_sha": pack.package_tree_sha256,
        "first_fail": "NONE",
    }
    return {
        "ok": True,
        "schema": "FHS5.PLP.Guide.Receive@1",
        "identity": pack.identity,
        "keys": keys,
        "nine_key_count": len(keys),
        "package_bytes": sum(len(f.raw) for f in pack.files.values()),
        "package_sha256": canonical_sha(
            {k: v.sha256 for k, v in sorted(pack.files.items())}
        ),
        "permission_state": "NONE_GRANTED",
        "work_order_issued": False,
    }


def select_advice(context: dict, request: dict) -> dict:
    if context.get("permission_state") != "NONE_GRANTED":
        fail("GUIDE_NON_GRANT_VIOLATION", "context is not NONE_GRANTED")
    if request.get("permission_state") not in (None, "NONE_GRANTED"):
        fail("GUIDE_NON_GRANT_VIOLATION", "request attempts a grant")
    if request.get("subject") and request["subject"] != context["identity"]["subject_id"]:
        fail("NEW_SUBJECT_REVIEW_REQUIRED", "subject")
    return {
        "ok": True,
        "schema": "FHS5.PLP.Guide.Advice@1",
        "advice": [
            {
                "kind": "READ_NEXT",
                "target": "PD",
                "reason": "consume the complete clause before selecting an operation",
            },
            {
                "kind": "STOP_IF_MISSING",
                "target": "OBLIGATION",
                "reason": "no evidence means no claim; do not manufacture a receipt",
            },
        ],
        "permission_state": "NONE_GRANTED",
        "work_order_issued": False,
        "subject_writes": [],
    }


def render_thin(mode: str, context: dict, advice: dict, *, resume: bool = False) -> dict:
    if mode not in ("PACKAGE_FIRST", "CONTEXT_AUGMENTED"):
        fail("SCHEMA_UNSUPPORTED", mode)
    if advice.get("permission_state") != "NONE_GRANTED":
        fail("GUIDE_NON_GRANT_VIOLATION", "advice grant")
    keys = context.get("keys", {})
    missing = [k for k in NINE_KEYS if k not in keys]
    if missing:
        fail("DELTA_UNVERIFIED", ",".join(missing))
    title = "ThinResume" if resume else "ThinStart"
    lines = [
        f"# {title} [{mode}]",
        f"subject: {keys['subject']}",
        f"scope: {keys['scope']}",
        f"source_sha: {keys['source_sha']}",
        f"repo_head: {keys['repo_head']}",
        f"host_id: {keys['host_id']}",
        f"policy_epoch: {keys['policy_epoch']}",
        f"oracle_sha: {keys['oracle_sha']}",
        f"world_raw_sha: {keys['world_raw_sha']}",
        f"first_fail: {keys['first_fail']}",
        "",
        "permission_state: NONE_GRANTED",
        "work_order_issued: false",
    ]
    if mode == "CONTEXT_AUGMENTED":
        lines.append("mode_note: reuse prior context only when the nine keys match")
    else:
        lines.append("mode_note: package-first; do not import prior context")
    for item in advice.get("advice", []):
        lines.append(f"- {item['kind']} {item['target']}: {item['reason']}")
    text = "\n".join(lines) + "\n"
    return {
        "ok": True,
        "schema": f"FHS5.PLP.Guide.{title}@1",
        "mode": mode,
        "text": text,
        "sha256": sha256_bytes(text.encode("utf-8")),
        "permission_state": "NONE_GRANTED",
        "work_order_issued": False,
    }


def verify_periods(before: dict, after: dict) -> dict:
    for label, period in (("before", before), ("after", after)):
        missing = [k for k in NINE_KEYS if k not in period.get("keys", {})]
        if missing:
            return {"verified": False, "token": "DELTA_UNVERIFIED", "detail": f"{label}:{missing}"}
    if before["keys"]["subject"] != after["keys"]["subject"]:
        return {"verified": False, "token": "NEW_SUBJECT_REVIEW_REQUIRED", "detail": "subject"}
    if before["keys"]["scope"] != after["keys"]["scope"]:
        return {"verified": False, "token": "NEW_SUBJECT_REVIEW_REQUIRED", "detail": "scope"}
    if before.get("period_id") == after.get("period_id") and before.get("period_id"):
        return {"verified": False, "token": "DELTA_UNVERIFIED", "detail": "same period id"}
    return {"verified": True, "token": "OK", "detail": "two independent periods"}


def compare_material(
    before: dict,
    after: dict,
    *,
    original_verifier: Callable[[dict, dict], dict] | None = None,
) -> dict:
    if original_verifier is None or not callable(original_verifier):
        fail("DELTA_UNVERIFIED", "original_verifier is not callable")
    verdict = original_verifier(before, after)
    if not verdict.get("verified"):
        fail("DELTA_UNVERIFIED", str(verdict))
    diffs = []
    for key in NINE_KEYS:
        b = before["keys"].get(key)
        a = after["keys"].get(key)
        if b != a:
            diffs.append({"key": key, "before": b, "after": a})
    if not diffs:
        decision = "PARK_NO_DELTA"
    else:
        decision = "NEW_MATERIAL_EVIDENCE"
    return {
        "ok": True,
        "schema": "FHS5.PLP.Guide.MaterialDelta@1",
        "decision": decision,
        "diffs": diffs,
        "before_period": before.get("period_id"),
        "after_period": after.get("period_id"),
        "verifier": verdict,
        "permission_state": "NONE_GRANTED",
        "work_order_issued": False,
    }
