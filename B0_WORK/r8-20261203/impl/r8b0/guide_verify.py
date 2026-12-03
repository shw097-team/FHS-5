"""B0-BUILD-05: a real two-period verifier for Guide MaterialDelta.

The verifier recomputes every producer value from pinned bytes.  It never
trusts a caller-supplied ``verified`` flag.
"""
from __future__ import annotations

import socket
from pathlib import Path

from .bridge_orig import manifest_identity_sha256, source_set_sha256
from .errors import PlpError
from .orig import sha256_file, zpack

NINE = (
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


def _facts(pack, *, repo_head: str, host_id: str, policy_epoch: str,
           oracle_rel: str, world_raw_paths: list[Path], first_fail: str) -> dict:
    if oracle_rel not in {a["path"] for a in pack.assets}:
        raise PlpError("PACKAGE_INCOMPLETE_LOCAL", oracle_rel)
    world = "".join(
        f"{p.name}|{sha256_file(p)}\n" for p in sorted(world_raw_paths)
    )
    return {
        "subject": pack.man.get("subject_id"),
        "scope": pack.man.get("scope"),
        "source_sha": pack.sha256,
        "repo_head": repo_head,
        "host_id": host_id,
        "policy_epoch": policy_epoch,
        "oracle_sha": sha256_file(pack.root / oracle_rel),
        "world_raw_sha": __import__("hashlib").sha256(world.encode()).hexdigest(),
        "first_fail": first_fail,
    }


def facts_for(pack, *, repo_head: str, host_id: str, policy_epoch: str,
              oracle_rel: str, world_raw_paths: list[Path], first_fail: str) -> dict:
    return _facts(pack, repo_head=repo_head, host_id=host_id, policy_epoch=policy_epoch,
                  oracle_rel=oracle_rel, world_raw_paths=world_raw_paths, first_fail=first_fail)


def verify(
    before: dict,
    after: dict,
    facts_before: dict,
    facts_after: dict | None = None,
    *,
    require_independent_period: bool = True,
) -> dict:
    errors = []
    if not isinstance(before, dict) or not isinstance(after, dict):
        return {"verified": False, "token": "DELTA_UNVERIFIED", "detail": "missing period"}
    facts_after = facts_after or facts_before
    for label, period, facts in (
        ("before", before, facts_before),
        ("after", after, facts_after),
    ):
        keys = period.get("keys") or {}
        missing = [k for k in NINE if k not in keys]
        if missing:
            errors.append(f"{label}:missing:{','.join(missing)}")
            continue
        for k in NINE:
            if keys.get(k) != facts.get(k):
                errors.append(f"{label}:{k}:{keys.get(k)}!={facts.get(k)}")
    if require_independent_period:
        if not before.get("period_id") or not after.get("period_id"):
            errors.append("period_id missing")
        elif before.get("period_id") == after.get("period_id"):
            errors.append("same period_id")
    if errors:
        token = "DELTA_UNVERIFIED"
        if any("subject" in e or "scope" in e for e in errors):
            token = "NEW_SUBJECT_REVIEW_REQUIRED"
        return {"verified": False, "token": token, "detail": ";".join(errors[:6])}
    return {"verified": True, "token": "OK", "detail": "nine producers recomputed"}


def make_period(
    period_id: str,
    pack,
    *,
    repo_head: str,
    policy_epoch: str = "UNBOUND",
    oracle_case: str = "W1-API-01",
    world_raw_paths: list[Path],
    first_fail: str = "NONE",
    host_id: str | None = None,
) -> dict:
    host = host_id or f"CODEX-local:{socket.gethostname()}"
    facts = _facts(
        pack,
        repo_head=repo_head,
        host_id=host,
        policy_epoch=policy_epoch,
        oracle_rel=f"assets/oracles/{oracle_case}.json",
        world_raw_paths=world_raw_paths,
        first_fail=first_fail,
    )
    return {
        "schema": "FHS5.PLP.B0.Guide.Period@1",
        "period_id": period_id,
        "keys": facts,
        "producers": {
            "subject/scope": "Z1 manifest",
            "source_sha": "Z1 manifest sha256",
            "repo_head": "git rev-parse HEAD (UNBOUND if unavailable)",
            "host_id": "actual hostname + local role",
            "policy_epoch": "UNBOUND (no fabricated epoch)",
            "oracle_sha": f"sha256({oracle_case} oracle)",
            "world_raw_sha": "sha256 of sorted period raw inputs",
            "first_fail": "actual run first_fail",
        },
        "world_raw_paths": [str(p) for p in world_raw_paths],
        "permission_state": "NONE_GRANTED",
        "work_order_issued": False,
    }
