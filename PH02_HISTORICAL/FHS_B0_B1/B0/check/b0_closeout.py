#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Package the r6 closeout: delta payload, strict B1 read, C/H, seal, ZIP."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402
import b0_b1_readback as rb  # noqa: E402


def sha(p: Path) -> str:
    return c.sha256_file(p)


def copy_file(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def copy_tree(src: Path, dst: Path) -> None:
    for p in sorted(src.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            copy_file(p, dst / p.relative_to(src))


def git(*args: str) -> str:
    r = subprocess.run(["git", "-C", str(c.repo_root()), *args],
                       capture_output=True, text=True, timeout=60)
    return r.stdout.strip()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-root", required=True)
    ap.add_argument("--delivery-root", required=True)
    ap.add_argument("--prev-r2", required=True)
    ap.add_argument("--prev-r5", required=True)
    ap.add_argument("--b0-root", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--z2", required=True)
    ap.add_argument("--zip-stage", required=True)
    a = ap.parse_args(argv)

    run = Path(a.run_root).resolve()
    out = Path(a.delivery_root).resolve()
    if out.exists():
        raise SystemExit(f"delivery root exists: {out}")
    out.mkdir(parents=True)
    payload = out / "B0_PAYLOAD"
    payload.mkdir()

    r2 = Path(a.prev_r2).resolve()
    r5 = Path(a.prev_r5).resolve()
    b0 = Path(a.b0_root).resolve()
    z1 = Path(a.z1).resolve()
    z2 = Path(a.z2).resolve()
    repo = c.repo_root()

    # code delta
    copy_tree(repo / "B0" / "check", payload / "code" / "check")
    copy_tree(repo / "B0" / "impl", payload / "code" / "impl")

    # new actual raw
    for name in ("results.json", "required_catalog.json",
                 "case_reconciliation.json", "ecp_ledger.json",
                 "w0_dependency.json", "c1_supplement.json",
                 "host01_realization.json", "q4_reproduction.json",
                 "reuse_record.json"):
        src = run / name
        if src.is_file():
            copy_file(src, payload / "run" / name)
    for name in ("c3", "c6", "c7", "c8"):
        src = run / name
        if src.is_dir():
            copy_tree(src, payload / "run" / name)

    # same-position reuse receipts from r5
    copy_tree(r5 / "reuse_r2", payload / "reuse_r2")

    head = git("rev-parse", "HEAD")
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    pins = {
        "schema": "FHS5.PLP.B0.Pins@3",
        "run_id": json.loads((run / "results.json").read_text(encoding="utf-8"))["run_id"],
        "base_head": head,
        "branch": branch,
        "subject": "FHS-5_PLP/W1",
        "scope": "W1-NF-01",
        "z1_manifest_sha256": sha(z1 / "05_W1_SOURCE_MANIFEST.json"),
        "z2_manifest_sha256": sha(z2 / "05_W2_SOURCE_MANIFEST.json"),
        "b0_manifest_sha256": sha(b0 / "04_SOURCE_MANIFEST.json"),
        "previous_r2_manifest_sha256": sha(r2 / "PAYLOAD_MANIFEST.json"),
        "previous_r5_manifest_sha256": sha(r5 / "PAYLOAD_MANIFEST.json"),
    }
    (payload / "PINS.json").write_text(
        json.dumps(pins, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")

    r2res = json.loads((r2 / "run" / "results.json").read_text(encoding="utf-8"))
    r5res = json.loads((r5 / "run" / "results.json").read_text(encoding="utf-8"))
    newres = json.loads((run / "results.json").read_text(encoding="utf-8"))
    evidence = {
        "schema": "FHS5.PLP.B0.EvidenceIndex@1",
        "reuse": [
            {"role": "r2 full Q1-Q8",
             "path": str(r2),
             "manifest_sha256": sha(r2 / "PAYLOAD_MANIFEST.json"),
             "results_sha256": sha(r2 / "run" / "results.json"),
             "verdicts": r2res.get("results")},
            {"role": "r5 targeted C6/C7/C8",
             "path": str(r5),
             "manifest_sha256": sha(r5 / "PAYLOAD_MANIFEST.json"),
             "results_sha256": sha(r5 / "run" / "results.json"),
             "verdicts": r5res.get("c6"), "c7": r5res.get("c7")},
            {"role": "adopted B0-MP r2",
             "path": str(b0),
             "manifest_sha256": sha(b0 / "04_SOURCE_MANIFEST.json")},
        ],
        "new": {
            "path": str(run),
            "results_sha256": sha(run / "results.json"),
            "verdict": newres.get("verdict"),
            "c3": newres.get("c3"),
            "c6": newres.get("c6", {}).get("verdict"),
            "c7": newres.get("c7", {}).get("verdict"),
            "c8": newres.get("c8"),
        },
        "change_cone": [
            "B0/check/b0_served_consumer.py -> C3/C6/C7/C8 consumer semantics",
            "B0/check/b0_off_on.py -> C7 two independent OFF/ON paths",
            "B0/check/b0_host_stages.py -> C6 typed child FirstFail",
            "B0/check/b0_native_probe.py -> C7 portable cold OFF + manifest identity",
            "B0/check/b0_b1_readback.py -> C8 exact pin, one-read, containment, claim binding",
            "B0/check/b0_targeted.py -> C1/C3/C8 rollup and reuse identity",
            "B0/impl/b0_case_consumer.py -> C8 W2 minimal READ fields",
        ],
    }
    (payload / "evidence_index.json").write_text(
        json.dumps(evidence, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")

    freeze = rb.freeze(str(payload))
    manifest_sha = freeze["manifest_sha256"]
    b1 = rb.read(
        str(payload), None, manifest_sha, "FHS-5_PLP/W1", "W1-NF-01",
        [str(repo)], str(z1), str(z2), str(b0), None)
    if b1["set_algebra"]["remaining_count"] != 113:
        raise SystemExit("B1 baseline moved: "
                         + str(b1["set_algebra"]["remaining_count"]))
    if b1["set_algebra"]["V_B0_count"] != 15:
        raise SystemExit("V_B0 moved: " + str(b1["set_algebra"]["V_B0_count"]))
    (out / "B1_READBACK.json").write_text(
        json.dumps(b1, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")

    q = {
        "schema": "FHS5.PLP.B0.QRollup@1",
        "baseline": {"r2": str(r2), "r5": str(r5), "r6": str(run)},
        "Q1": {"verdict": "PASS_REUSED",
               "evidence": "r2 q1 + r6 c1_supplement (HANDOFF_INCOMPLETE)",
               "new_negative": newres.get("c1_supplement")},
        "Q2": {"verdict": "PASS_REUSED", "evidence": "r2 q2 contracts/review/tracegraph"},
        "Q3": {"verdict": "REALIZATION_PASS_NEW",
               "evidence": "r6 c3 + c6 served/consumed + c7 two paths",
               "checks": newres.get("c3", {}).get("w1_api01", {}).get("checks"),
               "not_original_acceptance": True},
        "Q4": {"verdict": "PASS_REUSED",
               "evidence": "r2 q4 verified pair + r6 q4 byte reproduction",
               "reproduction": newres.get("reuse", {}).get("q4_reproduction")},
        "Q5": {"verdict": "PASS_REUSED",
               "evidence": "r2 q5 parity + rollback; no S5 switch"},
        "Q6": {"verdict": "PASS_LOCAL_NEW",
               "evidence": "r6 c6 seven stages + typed child negatives",
               "negatives": newres.get("c6", {}).get("negatives")},
        "Q7": {"verdict": "PASS_LOCAL_NEW",
               "evidence": "r6 c7 independent OFF/ON + observer + controls",
               "product": newres.get("c7", {}).get("product_task", {}).get("oracle_observations"),
               "controls": newres.get("c7", {}).get("controls")},
        "Q8": {"verdict": "PASS_LOCAL_NEW",
               "evidence": "r6 c8 W2 minimal READ + fresh served consumer",
               "w2": newres.get("c8", {}).get("w2_read")},
        "not_covered": [
            "distinct Checker/Consumer principal",
            "other Hosts 21 cells + 9 child",
            "W2 ISSUED/protected effect",
            "S5 switch",
            "B1-MP adoption and full remaining 113 atoms",
        ],
    }
    (out / "Q_ROLLUP.json").write_text(
        json.dumps(q, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")

    reconciliation = {
        "schema": "FHS5.PLP.B0.Reconciliation@1",
        "live": {"repo": "https://github.com/shw097-team/FHS-5",
                 "branch": branch, "head_before_closeout": head},
        "adopted": {"b0_mp_manifest_sha256":
                    sha(b0 / "04_SOURCE_MANIFEST.json"),
                    "state": "ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION"},
        "prior_actual": {
            "r2": {"manifest_sha256": sha(r2 / "PAYLOAD_MANIFEST.json"),
                   "verdicts": r2res.get("results")},
            "r5": {"manifest_sha256": sha(r5 / "PAYLOAD_MANIFEST.json"),
                   "c6": r5res.get("c6", {}).get("verdict"),
                   "c7": r5res.get("c7", {}).get("verdict")},
        },
        "keep": ["C1 W0 consume + 44 checklist", "C2 Z1/Z2 TPM/reviewer",
                 "C3 four APIs + BodyResolver", "C4 Guide two modes/nine keys",
                 "C5 six-file canonical + shadow parity/LastGood"],
        "new_delta": ["C3 real clause-table realization",
                      "C6 typed child FirstFail", "C7 independent OFF/ON consumers",
                      "C8 exact-pin single-read containment + W2 minimal READ"],
        "defer_candidates_not_adopted": [
            "PH-D01 other Hosts complete fit", "PH-D02/04 Legacy/FHS/3LM/HGK/Fabric/SBL carrier",
            "PH-D07 15-file projection and full dual ABI", "extra global Reader/Registry"],
        "pc10": {
            "rule": "same root cause across sessions max 2 substantive repairs with new material",
            "ledger": "no separate canonical ledger found; reconstructed from r2-r5 results",
            "k08_k12": "this run uses new material (independent consumers, typed child tokens, "
                       "single-read exact-pin containment, clause-table claim binding), "
                       "not a blind third retry",
        },
    }
    (out / "RECONCILIATION.json").write_text(
        json.dumps(reconciliation, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")

    blockers = {
        "schema": "FHS5.PLP.B0.Blockers@1",
        "status": "PARTIAL_SCOPED",
        "items": [
            {"id": "B0-K10-DISTINCT-PRINCIPAL", "state": "HOLD",
             "owner": "Human Owner", "impact": "SCOPED_B0_QUALIFIED not upgraded",
             "next": "distinct Checker/Consumer and Case Owner acceptance"},
            {"id": "B0-K07-OTHER-HOSTS", "state": "DEFER_CANDIDATE",
             "owner": "PH-D01 Owner", "impact": "21 cells + 9 child not observed",
             "next": "adopt PH-D01 scope decision"},
            {"id": "B1-MP-ADOPTION", "state": "CANDIDATE_NOT_ADOPTED",
             "owner": "B1 Owner", "impact": "no B1 construction admission"},
            {"id": "W2-ISSUED-EFFECT", "state": "NOT_ADMITTED",
             "owner": "Original Issuer", "impact": "no protected effect"},
            {"id": "S5-SWITCH", "state": "NOT_EXECUTED",
             "owner": "PLP Owner", "impact": "no canonical switch"},
            {"id": "B1-REMAINING", "state": "113 atoms",
             "owner": "B1 Owner", "impact": "B1 minimum not fully closed"},
        ],
    }
    (out / "BLOCKERS.json").write_text(
        json.dumps(blockers, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")

    (out / "ACTIVE_SET.md").write_text(
        "# Active set (WP-A)\n\n"
        "- WP-A: r5/v2/adopted baselines reconciled; see RECONCILIATION.json.\n"
        "- WP-B: C1-C5 kept; only the shared seams were touched.\n"
        "- WP-C: exact pin, one-read manifest, member containment, typed FirstFail.\n"
        "- WP-D: Z1 W1-API-01 two independent paths; Z2 W2-DELTA-01 minimal READ.\n"
        "- WP-E: C/H, B1 readback, seal and handoff; acceptance remains external.\n",
        encoding="utf-8", newline="\n")

    closeout = f"""# FHS-5 W1 B0 r6 CLOSEOUT

## Identity

- Repo: `https://github.com/shw097-team/FHS-5`
- Branch: `{branch}`
- Base HEAD: `{head}`
- Run: `{pins['run_id']}`
- Subject/scope: `FHS-5_PLP/W1` / `W1-NF-01`
- Adopted B0-MP 04 SHA-256: `{pins['b0_manifest_sha256']}`
- Z1 manifest SHA-256: `{pins['z1_manifest_sha256']}`
- Z2 manifest SHA-256: `{pins['z2_manifest_sha256']}`
- Payload manifest SHA-256: `{manifest_sha}`

## What changed (scoped delta)

Only the shared C3/C6/C7/C8 seams were repaired; the seven B0 builds and C1-C5
were kept.

- `b0_served_consumer.py`: the consumer now decides a named clause-table row
  (API, response terms, failure token) and rejects a wrong API/failure pair.
  Identity/hash/ACK alone is no longer sufficient.
- `b0_off_on.py`: OFF (cold Native `body_resolver`) and ON (Bridge clause) are
  two independent served productions with two independent consumers. OFF no
  longer consumes Bridge-generated context.
- `b0_host_stages.py`: child negatives record the actual typed token/exit from
  the child stdout (`BODY_RESOLVER_UNBOUND`, `SERVED_STALE`,
  `CONSUMER_UNVERIFIED`); the wrapper no longer invents a token from an
  arbitrary non-zero exit.
- `b0_native_probe.py`: portability fix plus manifest identity for the OFF
  served bytes.
- `b0_b1_readback.py`: formal read requires an external exact pin and an
  allowed root, reads the manifest once, parses the same bytes, resolves every
  member with `resolve_inside`/`read_bounded`, and binds each claim to its
  case/predicate/token evidence.
- `b0_case_consumer.py`: W2 minimal READ uses the selected fixture's effect,
  child and requirement references; it records typed missing material and
  claims no PARK.
- `b0_targeted.py`: adds the C3 realization and C8 W2 read to the run summary.

## Actual results

| Q | Result | Evidence |
|---|---|---|
| Q1 | PASS_REUSED | r2 q1 + r6 `HANDOFF_INCOMPLETE` |
| Q2 | PASS_REUSED | r2 contracts/review/tracegraph |
| Q3 | REALIZATION_PASS_NEW | r6 c3/c6/c7 two-path clause decision |
| Q4 | PASS_REUSED | r2 verified pair + byte reproduction |
| Q5 | PASS_REUSED | r2 parity + rollback; no S5 |
| Q6 | PASS_LOCAL_NEW | seven stages + typed child negatives |
| Q7 | PASS_LOCAL_NEW | independent OFF/ON + observer + controls |
| Q8 | PASS_LOCAL_NEW | W2-DELTA-01 minimal READ + fresh consumer |

Detailed receipts: `Q_ROLLUP.json`, `B0_PAYLOAD/run/results.json`,
`B0_PAYLOAD/run/c3`, `B0_PAYLOAD/run/c6`, `B0_PAYLOAD/run/c7`,
`B0_PAYLOAD/run/c8`.

## B0 qualification

- Technical seam output: `PASS_LOCAL` for the affected predicates.
- Overall B0 qualification: `PARTIAL_SCOPED`.
- Independent acceptance: `NOT_ADMITTED` (no distinct principal).
- `SCOPED_B0_QUALIFIED` is **not** claimed.

## B1 receipt

- Formula: `B1_min = (R - V_existing - V_B0) union I`.
- R: 130 total / 128 applicable / 2 reasoned N/A.
- V_B0: 15; I: empty; remaining: **113**.
- Counter-tests: add/invalidate/empty/wrong scope/wrong namespace/false
  claim/non-empty I/root outside all pass.
- B1-MP remains `CANDIDATE_NOT_ADOPTED`; this closeout does not admit B1
  construction.

## Not claimed

No W1 full wave, PH01 MVP, Checkpoint A, W2 effect, S5 switch, Release, other
Hosts, or independent acceptance. W2 remains READ/DRAFT only.
"""
    (out / "CLOSEOUT.md").write_text(closeout, encoding="utf-8", newline="\n")

    handoff = f"""# FHS-5 W1 B0 r6 HANDOFF

## Original identities

- B0-MP adopted: `{b0}`
- Prior r2 payload: `{r2}`
- Prior r5 payload: `{r5}`
- This payload: `{out / 'B0_PAYLOAD'}`
- Payload manifest SHA-256: `{manifest_sha}`

## Actual

The affected C3/C6/C7/C8 seams are now real:

- One named clause (`00_W1_PI_PD.md#6.3`, lines 321-335), text SHA-256
  `a91a0674c780cd7c8e35c4a7a662f2e84a8475de994dfa9184fe32009a604c2e`.
- OFF and ON each produce their own served bytes and run their own consumer;
  both decide the `explain_slice` row with
  `SEMANTICS_ORIGINAL_READER_UNBOUND`; a wrong API/failure pair is rejected.
- Seven CODEX stages pass locally; child negatives are typed stdout tokens.
- W2-DELTA-01 is READ only: effect `READ`, child `GuideDelta`, typed missing
  ISSUED grant/two independent periods, no effect.

## Reuse / ChangeCone / PC10

- Reused: r2 Q1-Q5/Q8 receipts, r5 C6/C7 baseline and `reuse_r2` case
  receipts.
- ChangeCone: consumer semantics -> C3/C6/C7/C8; OFF/ON -> C7; host
  negatives -> C6; readback -> C8; W2 read -> C8.
- PC10: no separate ledger was found; the r6 repairs use new material and are
  not blind repeats of the r4/r5 attempts.

## LastGood

- Prior r5 payload remains immutable at `{r5}`.
- Prior r2 payload remains immutable at `{r2}`.
- No canonical/Current/LastGood/ABI/S5 was changed by this run.

## Remaining / blockers

See `BLOCKERS.json`: distinct principal (HOLD), other Hosts (DEFER_CANDIDATE),
B1-MP adoption (CANDIDATE_NOT_ADOPTED), W2 ISSUED effect (NOT_ADMITTED), S5
(NOT_EXECUTED), B1 remaining 113.

## Receive / reproduce

```powershell
python -B B0\\check\\b0_b1_readback.py read `
  --payload-root <this>\\B0_PAYLOAD `
  --expect-manifest-sha256 {manifest_sha} `
  --expect-subject FHS-5_PLP/W1 --expect-scope W1-NF-01 `
  --allowed-root <R> `
  --z1 <Z1> --z2 <Z2> --b0-root <B0-MP>
```

Expected: `verified=true`, `remaining_count=113`, `V_B0_count=15`,
`readback_ok=true`.

## Next

1. Case Owner reviews `c3/w1_api01_realization.json`; original oracle stays
   `executable=false`.
2. A distinct principal performs Checker/Consumer acceptance.
3. Adopt/defer the named PH-D items before any new scope.
4. B1 work starts only after its own adoption; no W2 effect or S5 switch.
"""
    (out / "HANDOFF.md").write_text(handoff, encoding="utf-8", newline="\n")

    seal = {
        "schema": "FHS5.PLP.B0.Seal@1",
        "seal_kind": "AUTHOR_SELF_SEAL",
        "independent": False,
        "principal": "CODEX Native main agent (same principal as producer)",
        "payload_manifest_sha256": manifest_sha,
        "payload_member_count": freeze["member_count"],
        "b1_readback_sha256": sha(out / "B1_READBACK.json"),
        "closeout_sha256": sha(out / "CLOSEOUT.md"),
        "handoff_sha256": sha(out / "HANDOFF.md"),
        "b1_remaining": b1["set_algebra"]["remaining_count"],
        "b0_qualification": "PARTIAL_SCOPED",
        "independent_acceptance": "NOT_ADMITTED",
    }
    (out / "SEAL.json").write_text(
        json.dumps(seal, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")

    zip_base = Path(a.zip_stage).resolve()
    zip_path = zip_base.parent / (out.name + ".zip")
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(out.rglob("*")):
            if p.is_file():
                zf.write(p, p.relative_to(out).as_posix())
    copy_file(zip_path, out / zip_path.name)

    manifest = {
        "schema": "FHS5.PLP.B0.DeliveryManifest@1",
        "run_id": pins["run_id"],
        "files": [
            {"path": p.name, "bytes": p.stat().st_size, "sha256": sha(p)}
            for p in sorted(out.iterdir()) if p.is_file()
        ],
        "payload_manifest_sha256": manifest_sha,
        "payload_member_count": freeze["member_count"],
        "b1_remaining": b1["set_algebra"]["remaining_count"],
        "v_b0_count": b1["set_algebra"]["V_B0_count"],
    }
    (out / "DELIVERY_MANIFEST.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")
    print(json.dumps({"delivery": str(out), "manifest": manifest_sha,
                      "members": freeze["member_count"],
                      "remaining": b1["set_algebra"]["remaining_count"]},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
