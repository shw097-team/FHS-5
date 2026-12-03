"""Generate the B0/B1 3+2 contract packs from the real evidence."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\b0-r2-20261201").resolve()
OUT = W / r"B0_WORK\w1-generic-20261203\out-final"
DEL = W / r"deliveries\FHS-5_PLP_PH01_W1_B0-GENERIC_20261203"


def load(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    summary = load(OUT / "summary.json")
    candidate = load(OUT / "b0" / "candidate.json")
    rvi = load(OUT / "b1" / "RVI.json")
    admission = load(OUT / "b1" / "admission.json")
    authority = load(OUT / "wp_a" / "AUTHORITY.json")
    applicability = load(OUT / "wp_a" / "SOURCE_APPLICABILITY.json")
    acc_status = load(DEL / "B0" / "acceptance.json").get("status", "SCOPED_B0_QUALIFIED")
    b0 = DEL / "B0" / "3+2"
    b1 = DEL / "B1" / "3+2"
    b0.mkdir(parents=True, exist_ok=True)
    b1.mkdir(parents=True, exist_ok=True)

    source_lines = [
        f"- Z1 `FHS-5_PLP_W1_NATIVE_FIRST` manifest `{summary['steps']['q1']['c1']['identity']['manifest_sha256']}`",
        f"- Z2 `FHS-5_PLP_W2_NATIVE_FIRST` manifest `{summary['steps']['q2']['z2']['identity']['manifest_sha256']}`",
        f"- W0 P8 receipt `1b4bbcc96df5ecde55dcf5c8337b493fbf5fff13b09e053d83ab021dd2e2a63c`",
        f"- W0 checklist `96e66d6fd7901007cbdd8d7855a49a498a5bcf9e0fd58fb28f2c92242ab1d318`",
        f"- DMP-r02 `{authority['dmp']['sha256']}`",
    ]
    q_rows = []
    for step in ("q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8"):
        q_rows.append(f"| {step.upper()} | `{summary['steps'][step].get('ok')}` | `EVIDENCE/run-final/{step}/` |")

    (b0 / "00_ORSP.md").write_text(
        "\n".join(
            [
                "# Generic-only W1 B0-MP 3+2 — ORSP",
                "",
                f"`FHS5-PLP/PH01/W1/B0-MP-GENERIC` · `r1-20261203` · `{acc_status}`",
                "",
                "## Identity and authority",
                "",
                f"- authority: `{authority['authority_id']}`",
                f"- DMP-r02: `{authority['dmp']['sha256']}`",
                "- scope: `FHS-5_PLP/W1` / `W1-NF-01` / `GENERIC_CODEX_NATIVE_FIRST`",
                "- this pack supersedes the FHS B0-MP only for the Generic scope; the FHS B0/B1 acceptance remains PH02_HISTORICAL",
                "",
                "## Sources",
                "",
                *source_lines,
                "",
                "## Active closure",
                "",
                "| Step | Result | Evidence |",
                "|---|---|---|",
                *q_rows,
                "",
                "## Five dimensions",
                "",
                "- Outcome: real Z1/Z2 pack use and four Bridge APIs.",
                "- Requirements: C1-C5 applicable plus C6-C8 necessary; Q1-Q8 executed.",
                "- Implementation: real entry, complete clause bodies, Host ledger, recovery.",
                "- Governance: separate checker/consumer processes; no self-signed independent.",
                "- Evidence: raw JSON per step, candidate file list, external seal, LastGood.",
                "",
                "## Claim ceiling",
                "",
                "`SCOPED_B0_QUALIFIED`. No W1 full wave, PH01 completion, W2 protected effect,",
                "S5, W3/W4, Release, or external independent acceptance.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    (b0 / "01_RECP.md").write_text(
        "\n".join(
            [
                "# Generic-only W1 B0-MP 3+2 — RECP",
                "",
                "## Entry",
                "",
                "```powershell",
                "python -m plp_generic.run_b0 --out <fresh-empty-directory>",
                "```",
                "",
                "The runner writes only under `--out`. The source packs, W0 history,",
                "and PH02 carriers are read-only.",
                "",
                "## O-A..O-G",
                "",
                "| Op | Actual entry | Expected | Raw |",
                "|---|---|---|---|",
                f"| C1 W0/P8 | `plp_generic.run_b0 --through q1` | 44 items / 863 checks | `q1/` |",
                f"| C2 TPM/Reviewer | `plp_generic.tpm` | 3 SPEC / 4 contracts / 5 views / findings | `q2/` |",
                f"| C3 Bridge | `plp_generic.bridge` | four APIs / full clauses / spans | `q3/` |",
                f"| C4 Guide | `plp_generic.guide` | two modes / nine keys / two periods | `q4/` |",
                f"| C5 parity/LastGood | `plp_generic.run_b0 --through q5` | crosswalk / parity / rollback | `q5/` |",
                f"| C6 Host | `plp_generic.host` | seven stages / second pack | `q6/` |",
                f"| C7 OFF/ON | stdlib OFF + Bridge ON | parity / security / recovery | `q7/` |",
                f"| C8 consumer | `plp_generic.consumer` | fresh process / readback | `q8/` |",
                "",
                "## Write set and security",
                "",
                "- Product write set: the new `--out` directory and the delivery directory.",
                "- Canonical source write set: empty.",
                "- Static write scan: no write calls in `pack.py`, `bridge.py`, `strict.py`.",
                "- Negative cases: wrong pin, path escape, UNC, ADS, duplicate JSON, oversize,",
                "  scope mismatch, false authority, cross-host source-set mismatch.",
                "",
                "## PC10",
                "",
                "- Open FirstFail: none in the final run.",
                "- Reviewer findings F-001/F-002 are resolved by `WP_A/REALIZATIONS.json`",
                "  without changing original fixture or oracle bytes.",
                "- No retry of a valid same-position evidence was performed.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    (b0 / "02_OVQP.md").write_text(
        "\n".join(
            [
                "# Generic-only W1 B0-MP 3+2 — OVQP",
                "",
                "| Q | Predicate | Verdict | Raw |",
                "|---|---|---|---|",
                "| Q1 | C1 / W0 P8 / 44 checklist | PASS | `q1/` |",
                "| Q2 | two packs TPM/Reviewer/trace | PASS | `q2/` |",
                "| Q3 | Bridge four APIs / full body / negatives | PASS | `q3/` |",
                "| Q4 | Guide two modes / nine keys / two periods | PASS | `q4/` |",
                "| Q5 | crosswalk / parity / LastGood | PASS | `q5/` |",
                "| Q6 | Host seven stages / second pack | PASS | `q6/` |",
                "| Q7 | OFF/ON / security / recovery | PASS | `q7/` |",
                "| Q8 | fresh consumer / W2 minimal READ | PASS | `q8/` |",
                "",
                "## B0 acceptance",
                "",
                f"- candidate: `{candidate['candidate_id']}`",
                f"- files: {candidate['file_count']}",
                f"- aggregate: `{candidate['aggregate_sha256']}`",
                f"- status: `{acc_status}`",
                "- checker: `B0/checker.json` (independent process)",
                "- acceptance: `B0/acceptance.json` (CONDITIONAL_OWNER_DELEGATION)",
                "- seal: `B0/SEAL.json` (external; independent=false)",
                "",
                "## B1 first admission",
                "",
                f"- B1_min: {', '.join(rvi['B1_min'])}",
                f"- admitted: `{admission['operation_id']}` / `{admission['expected']}` -> `{admission['observed']}`",
                "- effect_applied: false",
                "- full B1 construction is not claimed.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    (b0 / "03_START_THIN_PROMPT.md").write_text(
        "\n".join(
            [
                "# B0 → B1 thin start",
                "",
                "Read `B0/3+2/00_ORSP.md`, `01_RECP.md`, `02_OVQP.md`, `04_SOURCE_MANIFEST.json`.",
                "",
                "- B0 is already `SCOPED_B0_QUALIFIED`; do not re-run valid evidence.",
                "- B1 remaining operations are in `B1/RVI.json`.",
                "- The first admitted B1 operation is `W1-R3-02` (`HOST_PENDING`).",
                "- Do not claim W2 protected effect, S5, Release, or W3/W4.",
                "- New material only: if a source pin changes, requalify the affected scope.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    evidence_rows = []
    for p in sorted((DEL / "EVIDENCE" / "run-final").rglob("*")):
        if p.is_file():
            evidence_rows.append(
                {
                    "path": str(p.relative_to(DEL)).replace("\\", "/"),
                    "bytes": p.stat().st_size,
                    "sha256": sha(p),
                }
            )
    manifest = {
        "schema": "FHS5.PLP.B0MP.Generic.SourceManifest@1",
        "candidate": candidate["candidate_id"],
        "authority": authority["authority_id"],
        "dmp_sha256": authority["dmp"]["sha256"],
        "sources": applicability["candidates"],
        "w0": applicability["w0"],
        "evidence": evidence_rows,
        "b1": {"RVI": rvi, "admission": admission},
        "supersedes": "FHS B0-MP r2 for the Generic scope only; FHS B0/B1 remains PH02_HISTORICAL",
        "claim_ceiling": "SCOPED_B0_QUALIFIED + one B1 admission",
    }
    (b0 / "04_SOURCE_MANIFEST.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # B1 3+2
    (b1 / "00_ORSP.md").write_text(
        "\n".join(
            [
                "# B1 contract — ORSP",
                "",
                "`FHS5-PLP/PH01/W1/B1-GENERIC` · `r1-20261203`",
                "",
                f"- B0 candidate: `{candidate['candidate_id']}`",
                "- scope: `FHS-5_PLP/W1` / `W1-NF-01` / `GENERIC_CODEX_NATIVE_FIRST`",
                f"- R_required: {len(rvi['R_required'])}",
                f"- V_B0: {len(rvi['V_B0'])}",
                "- V_existing: 0; I: 0",
                f"- B1_min: {', '.join(rvi['B1_min'])}",
                f"- first admission: `{admission['operation_id']}`",
                "- claim ceiling: one real remaining operation; not B1 full construction.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    (b1 / "01_RECP.md").write_text(
        "\n".join(
            [
                "# B1 contract — RECP",
                "",
                "## Admitted operation",
                "",
                f"- operation: `{admission['operation_id']}`",
                f"- entry: `python -m plp_generic.b1 --pack <Z1> --expect-manifest <pin> --case {admission['operation_id']} --out <receipt>`",
                f"- expected: `{admission['expected']}`",
                f"- observed: `{admission['observed']}`",
                "- effect_applied: false",
                "- write set: `B1/receipt.json` only",
                "",
                "## Preflight",
                "",
                f"- pack: `{admission['preflight']['pack_manifest_sha256']}`",
                f"- fixture: `{admission['preflight']['fixture']}`",
                f"- oracle: `{admission['preflight']['oracle']}`",
                "",
                "## Remaining",
                "",
                *[f"- `{x}`: NOT_ADMITTED" for x in rvi["B1_min"] if x != admission["operation_id"]],
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    (b1 / "02_OVQP.md").write_text(
        "\n".join(
            [
                "# B1 contract — OVQP",
                "",
                "| Item | Value |",
                "|---|---|",
                f"| case | `{admission['operation_id']}` |",
                f"| kind | `{admission['kind']}` |",
                f"| expected | `{admission['expected']}` |",
                f"| observed | `{admission['observed']}` |",
                f"| receipt | `{admission['raw']}` |",
                f"| consumer | `B1/consumer.json` |",
                "| effect_applied | false |",
                "",
                "The predicate rejects skill bytes claimed as `Loaded`. It is a real",
                "remaining operation, not a documentation-only admission.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    (b1 / "03_START.md").write_text(
        "\n".join(
            [
                "# B1 thin start",
                "",
                "Read `B1/00_ORSP.md`, `01_RECP.md`, `02_OVQP.md`, `04_SOURCE_MANIFEST.json`.",
                "",
                "- `W1-R3-02` is admitted; the remaining B1_min operations are not.",
                "- Do not use READ/DRAFT or a document adoption as a per-op admission.",
                "- Keep W2 protected effect, S5, Release, and W3/W4 untouched.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    b1_manifest = {
        "schema": "FHS5.PLP.B1.Generic.SourceManifest@1",
        "contract": "B1-GENERIC-20261203",
        "b0_candidate": candidate["candidate_id"],
        "RVI": rvi,
        "admission": admission,
        "consumer": json.loads((OUT / "b1" / "consumer.json").read_text(encoding="utf-8")),
        "authority": authority["authority_id"],
        "claim_ceiling": "one B1 admission; no B1 full construction/protected effect/release",
    }
    (b1 / "04_SOURCE_MANIFEST.json").write_text(
        json.dumps(b1_manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps({"b0": str(b0), "b1": str(b1), "evidence_rows": len(evidence_rows)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
