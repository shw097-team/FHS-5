"""Seven-stage local Host ledger with anti-substitution rules."""
from __future__ import annotations

import json
from pathlib import Path

from .strict import sha256_bytes, sha256_file


def ledger(
    *,
    entry: str,
    manifest_sha: str,
    invocation: dict,
    served: dict,
    consumed: dict | None,
    policy_epoch: str = "UNBOUND",
) -> dict:
    stages = {
        "Selected": {
            "state": "OBSERVED_LOCAL",
            "evidence": {"entry": entry, "exists": Path(entry).exists()},
        },
        "Loaded": {
            "state": "OBSERVED_LOCAL",
            "evidence": {"manifest_sha256": manifest_sha},
        },
        "Installed": {
            "state": "REASONED_NA_NATIVE_ENTRY",
            "evidence": {
                "reason": "the product is invoked as a native Python module; no installer is required",
                "not_a_pass": True,
            },
        },
        "Bound": {
            "state": "OBSERVED_LOCAL",
            "evidence": {
                "manifest_sha256": manifest_sha,
                "policy_epoch": policy_epoch,
                "scope": invocation.get("scope"),
            },
        },
        "Invoked": {
            "state": "OBSERVED_LOCAL",
            "evidence": {
                "argv": invocation.get("argv"),
                "cwd": invocation.get("cwd"),
                "exit": invocation.get("exit"),
                "stdout_sha256": invocation.get("stdout_sha256"),
                "stderr_sha256": invocation.get("stderr_sha256"),
                "timeout_ms": invocation.get("timeout_ms"),
            },
        },
        "ActualServed": {
            "state": "OBSERVED_LOCAL",
            "evidence": {
                "served_bytes_sha256": served.get("sha256"),
                "served_bytes": served.get("bytes"),
                "scope_echo": served.get("scope"),
            },
        },
        "Consumed": {
            "state": "OBSERVED_LOCAL" if consumed else "NOT_OBSERVED",
            "evidence": consumed or {},
        },
    }
    if consumed is None:
        stages["Consumed"] = {"state": "NOT_OBSERVED", "evidence": {}}
    return {
        "ok": True,
        "schema": "FHS5.PLP.Host.Ledger@1",
        "host_id": "CODEX-local",
        "stages": stages,
        "stage_order": [
            "Selected",
            "Loaded",
            "Installed",
            "Bound",
            "Invoked",
            "ActualServed",
            "Consumed",
        ],
        "rules": {
            "skill_bytes_are_not_loaded": True,
            "exit_zero_is_not_served": True,
            "cross_host_substitution": "HOST_ABI_DRIFT",
        },
    }


def served_from_bytes(data: bytes, scope: str) -> dict:
    return {"sha256": sha256_bytes(data), "bytes": len(data), "scope": scope}
