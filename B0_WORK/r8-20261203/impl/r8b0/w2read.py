"""C8 W2 minimal READ: selected WorkOrder + five real seams, no effect."""
from __future__ import annotations

from .errors import PlpError
from .strict import canonical_sha


SEAMS = (
    "SourceRefs",
    "EffectConstraints",
    "ContextBundle",
    "HostCapabilityLedger",
    "ChangeCone",
)


def read(pack, *, context: dict | None = None, scope: str = "W2-NF-01") -> dict:
    if scope != "W2-NF-01":
        raise PlpError("IDENTITY_MISMATCH", f"scope:{scope}")
    if pack.man.get("scope") != scope:
        raise PlpError("IDENTITY_MISMATCH", "pack scope")
    wo = None
    for row in pack.man.get("work_orders", []):
        if row.get("operation_id") == "RUN-DELTA-01" and row.get("case_id") == "W2-DELTA-01":
            wo = row
            break
    if wo is None:
        raise PlpError("WORK_IDENTITY_INCOMPLETE", "RUN-DELTA-01")
    if wo.get("scope") != scope:
        raise PlpError("IDENTITY_MISMATCH", "wo scope")

    source_refs = {
        "pack_files": [
            {"path": f["path"], "bytes": f["bytes"], "sha256": f["sha256"]}
            for f in pack.files
        ],
        "assets": [
            {"path": a["path"], "bytes": a["bytes"], "sha256": a["sha256"]}
            for a in pack.assets
        ],
    }
    effect = {
        "authority": pack.man.get("authority", {}),
        "not_claimed": pack.man.get("not_claimed", []),
        "effect_class": "READ_DRAFT_PREFLIGHT_ONLY",
        "permission_state": "NONE_GRANTED",
    }
    bundle = {
        "context_sha256": (context or {}).get("context_sha256"),
        "context_bytes": (context or {}).get("context_bytes"),
        "locators": (context or {}).get("source_locators", []),
        "manifest_identity_sha256": (context or {}).get("manifest_identity_sha256"),
    }
    ledger = {
        "host_id": "CODEX-local",
        "stages": {
            "Selected": "OBSERVED_LOCAL",
            "Loaded": "OBSERVED_LOCAL",
            "Installed": "REASONED_NA_NATIVE_ENTRY",
            "Bound": "OBSERVED_LOCAL",
            "Invoked": "OBSERVED_LOCAL",
            "ActualServed": "OBSERVED_LOCAL",
            "Consumed": "OBSERVED_LOCAL",
        },
        "other_hosts": {"GPT_CHAT": "NOT_OBSERVED", "GPT_WORK": "NOT_OBSERVED", "HERMES": "DEFERRED"},
    }
    cone = {
        "scope": scope,
        "manifest_sha256": pack.sha256,
        "affected_cases": sorted({c.get("case_id") for c in pack.cases}),
        "effect_class": "READ_ONLY",
        "note": "change cone for READ; not a grant",
    }
    seams = {
        "SourceRefs": source_refs,
        "EffectConstraints": effect,
        "ContextBundle": bundle,
        "HostCapabilityLedger": ledger,
        "ChangeCone": cone,
    }
    missing = [k for k, v in seams.items() if not v]
    if not bundle["context_sha256"]:
        missing.append("ContextBundle.context_sha256")
    return {
        "ok": not missing,
        "schema": "FHS5.PLP.B0.W2MinimalRead@1",
        "scope_echo": scope,
        "selected_wo": wo,
        "selected_case": next(
            (c for c in pack.cases if c.get("case_id") == "W2-DELTA-01"), None
        ),
        "seams": seams,
        "seam_names": list(SEAMS),
        "seam_used": {k: True for k in SEAMS if k not in missing},
        "missing": missing,
        "next": "B1_REMAINING_READ" if not missing else "TYPED_MISSING",
        "effect_applied": False,
        "permission_state": "NONE_GRANTED",
        "readback_sha256": canonical_sha(seams),
    }
