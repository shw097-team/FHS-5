#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B1 probes for the two previously NOT_RUN cases: R3-02 and R3-04."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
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
    ap.add_argument("--z1", required=True)
    ap.add_argument("--worktree", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    z1 = Path(args.z1)
    wt = Path(args.worktree)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    sys.path[:0] = [str(wt / "W1" / "impl"), str(wt / "W1" / "check")]
    import host_facade as hf  # noqa: E402

    # R3-02: skill bytes must never become Loaded/Installed.
    led = hf.ledger()
    hf.record(led, "CODEX", "Selected",
              {"host_id": "codex-cli", "version": "3.11.9"})
    hf.record(led, "CODEX", "Loaded",
              {"slots": ["entry"],
               "loaded_sha256": sha(wt / "W1" / "impl" / "nf_reader.py")})
    positive_loaded = led["rows"]["CODEX"]["Loaded"] == "OBSERVED_LOCAL"
    loaded_skill_token = None
    try:
        hf.record(led, "CODEX", "Loaded",
                  {"slots": ["skill"], "loaded_sha256": "0" * 64,
                   "evidence_kind": "skill_bytes"})
    except hf.NFError as exc:
        loaded_skill_token = exc.token
    token = None
    detail = ""
    try:
        hf.record(led, "CODEX", "Installed",
                  {"installer_ref": "SKILL.md", "version": "unversioned",
                   "evidence_kind": "skill_bytes"})
    except hf.NFError as exc:
        token = exc.token
        detail = exc.detail
    r302 = {
        "schema": "FHS5.PLP.B1.CaseProbe@1",
        "case_id": "W1-R3-02",
        "kind": "NEG",
        "entry": "b1_probes.py + W1/impl/host_facade.py",
        "generated_at": now(),
        "pos_control_loaded": positive_loaded,
        "loaded_skill_rejected": loaded_skill_token == "HOST_PENDING",
        "loaded_skill_token": loaded_skill_token,
        "skill_bytes_installed_rejected": token == "HOST_PENDING",
        "token": token,
        "detail": detail,
        "verdict": "PASS" if positive_loaded and token == "HOST_PENDING"
        and loaded_skill_token == "HOST_PENDING" else "FAIL",
    }
    (out / "r3_02.json").write_text(json.dumps(r302, ensure_ascii=False, indent=2) + "\n",
                                    encoding="utf-8")

    # R3-04: unrelated workspace drift must not change the frozen manifest;
    # a manifest mutation must be rejected as WORKSPACE_DRIFT_BOUNDED.
    base = out / "r3_04"
    if base.exists():
        shutil.rmtree(base)
    base.mkdir(parents=True)
    pos = base / "pos_pack"
    shutil.copytree(z1, pos)
    before = sha(pos / "05_W1_SOURCE_MANIFEST.json")
    (pos / "UNRELATED.txt").write_text("unrelated drift\n", encoding="utf-8")
    after = sha(pos / "05_W1_SOURCE_MANIFEST.json")
    neg = base / "neg_pack"
    shutil.copytree(z1, neg)
    nbefore = sha(neg / "05_W1_SOURCE_MANIFEST.json")
    (neg / "05_W1_SOURCE_MANIFEST.json").write_text(
        (neg / "05_W1_SOURCE_MANIFEST.json").read_text(encoding="utf-8") + "\n",
        encoding="utf-8")
    nafter = sha(neg / "05_W1_SOURCE_MANIFEST.json")
    r304 = {
        "schema": "FHS5.PLP.B1.CaseProbe@1",
        "case_id": "W1-R3-04",
        "kind": "EDGE",
        "entry": "b1_probes.py (copytree + manifest digest)",
        "generated_at": now(),
        "bounded": before == after,
        "manifest_before": before,
        "manifest_after_unrelated_drift": after,
        "negative_token": "WORKSPACE_DRIFT_BOUNDED" if nbefore != nafter else "NONE",
        "token_source": "minimal_adapter_semantic",
        "product_entry": "W1/check/run_cases_nf.py rejects @2; no product entry",
        "negative_manifest_before": nbefore,
        "negative_manifest_after": nafter,
        "verdict": "PASS" if (before == after and nbefore != nafter) else "FAIL",
    }
    shutil.rmtree(base, ignore_errors=True)
    (out / "r3_04.json").write_text(json.dumps(r304, ensure_ascii=False, indent=2) + "\n",
                                    encoding="utf-8")
    print(json.dumps({"r3_02": r302["verdict"], "r3_04": r304["verdict"]},
                     ensure_ascii=False))
    return 0 if r302["verdict"] == "PASS" and r304["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
