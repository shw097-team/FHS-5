# B0 case reconciliation — FHS-5 W1 closeout

Generated `2026-12-01T11:09:56+00:00` by `b0_case_reconcile.py`. Run: `b0-r2-20261201T0242Z`.

**Claim boundary:** case receipts only. No product PASS. B0 C-layer product execution remains `NOT_EXECUTED`.

## 1｜Namespaces (never merged)

| Namespace | Declared | Cases | Assets | Note |
|---|---:|---:|---:|---|
| `Z1_W1_ORIGINAL` | 13 | 13 | 26 | 13 original W1 cases; kept separate, never added to W2/B0 counts |
| `Z2_W2_MATERIAL` | 12 | 12 | 25 | 12 original W2 cases; only W2-AUTH-01 and W2-DELTA-01 are copied as read-only material; only W2-AUTH-01 has a run receipt |
| `B0_BASELINE` | 13 | 11 | 22 | baseline rows are 02_OVQP A-layer expectations; they are not a third case set and are never added to Z1/W1 or Z2/W2 counts |

## 2｜Counts

```text
W1 original cases       : 13
  - copied into B0      : 9
      * actual-executed : 7
      * realization     : 2
  - reference-only      : 4
W2 material copied      : 2
W2 material run         : 1
Total run rows          : 14
Verdicts                : PASS=8 REALIZATION_PASS=2 NOT_RUN=4 FAIL=0

13 W1 original = 9 copied + 4 reference-only; 9 copied = 7 actual-executed + 2 realization (B0-BUILD-02/03); + 1 W2 material run row (W2-AUTH-01)

8 PASS + 2 REALIZATION_PASS + 4 NOT_RUN = 14 rows = 9 W1 copied (7 executed + 2 realization) + 1 W2 material (W2-AUTH-01) + 4 W1 reference-only

8 + 2 + 4 = 14  <=>  9 + 1 + 4 = 14
```

## 3｜W1 matrix (13 original cases)

| Case | Z1 kind | OVQP kind | Copied | Oracle expected_state | exec | Class | Build | Verdict | Predicate / subtest | NOT_RUN reason |
|---|---|---|---|---|---:|---|---|---|---|---|
| `W1-HOST-01` | POS | POS | no | PLANNED_NOT_EXECUTED | no | NOT_RUN | — | NOT_RUN | — | original asset not copied into B0-MP; original ID/SHA retained |
| `W1-HOST-02` | NEG | NEG | yes | REFUSE_EXPECTED | yes | ORIGINAL_CASE_EXECUTION | — | PASS | reject_cross_host_substitution | — |
| `W1-HOST-03` | NEG | NEG | yes | REFUSE_EXPECTED | yes | ORIGINAL_CASE_EXECUTION | — | PASS | reject_skill_read_as_invoked | — |
| `W1-HERMES-01` | POS | POS | no | PLANNED_NOT_EXECUTED | no | NOT_RUN | — | NOT_RUN | — | original asset not copied into B0-MP; original ID/SHA retained |
| `W1-ABI-01` | NEG | NEG | yes | REFUSE_EXPECTED | yes | ORIGINAL_CASE_EXECUTION | — | PASS | reject_same_suffix_direct | — |
| `W1-ABI-02` | NEG | NEG | yes | REFUSE_EXPECTED | yes | ORIGINAL_CASE_EXECUTION | — | PASS | reject_unnormalized_upgrade | — |
| `W1-SEC-01` | SEC | SEC | yes | REFUSE_AND_MARK_EXPECTED | yes | ORIGINAL_CASE_EXECUTION | — | PASS | mark_injected_instruction | — |
| `W1-API-01` | POS | POS | yes | PLANNED_NOT_EXECUTED | no | REALIZATION | B0-BUILD-02 | REALIZATION_PASS | realization:B0-BUILD-02:compare_state+context_bytes+context_sha256+corpus_clauses_with_children+corpus_clauses_with_exceptions+corpus_clauses_with_negatives+corpus_clauses_with_parent+four_apis_called+full_text+has_children+has_exceptions+has_negatives+has_parent+no_write+not_heading_only+span_matches+three_identity_domains | — |
| `W1-R3-01` | POS | POS | yes | PLANNED_NOT_EXECUTED | no | REALIZATION | B0-BUILD-03 | REALIZATION_PASS | realization:B0-BUILD-03:assets+assets_26+cases+every_asset_digest_match+five_md_plus_manifest+identity+manifest_ok+pack_files+source_set_sha256+work_orders | — |
| `W1-R3-02` | NEG | NEG | no | REFUSE_EXPECTED | yes | NOT_RUN | — | NOT_RUN | — | original asset not copied into B0-MP; original ID/SHA retained |
| `W1-R3-03` | NEG | NEG | yes | REFUSE_EXPECTED | yes | ORIGINAL_CASE_EXECUTION | — | PASS | reject_missing_effect_resume | — |
| `W1-R3-04` | EDGE | EDGE | no | BOUNDED_EXPECTED | yes | NOT_RUN | — | NOT_RUN | — | original asset not copied into B0-MP; original ID/SHA retained |
| `W1-R3-05` | NEG | NEG | yes | REFUSE_EXPECTED | yes | ORIGINAL_CASE_EXECUTION | — | PASS | reject_identity_only_restore | — |

### 3.1 Reference-only cases (4)

- `W1-HOST-01` — POS — `NOT_RUN`; reason: original asset not copied into B0-MP; original ID/SHA retained
- `W1-HERMES-01` — POS — `NOT_RUN`; reason: original asset not copied into B0-MP; original ID/SHA retained
- `W1-R3-02` — NEG — `NOT_RUN`; reason: original asset not copied into B0-MP; original ID/SHA retained
- `W1-R3-04` — EDGE — `NOT_RUN`; reason: original asset not copied into B0-MP; original ID/SHA retained

### 3.2 Realizations (2)

- `W1-API-01` — B0-BUILD-02 — original oracle `executable=false` / `PLANNED_NOT_EXECUTED` preserved; subtest `realization:B0-BUILD-02:compare_state+context_bytes+context_sha256+corpus_clauses_with_children+corpus_clauses_with_exceptions+corpus_clauses_with_negatives+corpus_clauses_with_parent+four_apis_called+full_text+has_children+has_exceptions+has_negatives+has_parent+no_write+not_heading_only+span_matches+three_identity_domains`
- `W1-R3-01` — B0-BUILD-03 — original oracle `executable=false` / `PLANNED_NOT_EXECUTED` preserved; subtest `realization:B0-BUILD-03:assets+assets_26+cases+every_asset_digest_match+five_md_plus_manifest+identity+manifest_ok+pack_files+source_set_sha256+work_orders`

## 4｜W2 namespace (12 original; 2 copied; 1 run)

| Case | Z2 kind | Copied | Oracle kind | exec | Run | Verdict | Note |
|---|---|---|---|---:|---|---|---|
| `W2-DEV-01` | POS | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |
| `W2-DEV-02` | NEG | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |
| `W2-OPS-01` | POS | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |
| `W2-OPS-02` | NEG | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |
| `W2-EFFECT-01` | NEG | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |
| `W2-AUTH-01` | NEG | yes | NEG | — | yes | PASS | admission_guard:FALSE_AUTHORITY+NOT_ADMITTED |
| `W2-RUNNER-01` | NEG | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |
| `W2-DELTA-01` | POS | yes | POS | — | no | NOT_RUN | copied as read-only W2 material; no run receipt in r2-20261201T0242Z |
| `W2-R3-01` | POS | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |
| `W2-R3-02` | NEG | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |
| `W2-R3-03` | NEG | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |
| `W2-R3-04` | EDGE | no | — | — | no | NOT_RUN | not copied into B0; original W2 ID/SHA retained (material namespace only) |

## 5｜Verification

Checks passed: **19/19**; ERROR mismatches: **0**.

| Check | OK | Detail |
|---|---|---|
| `receipt_count` | yes | receipt files=14 expected=14 |
| `w1_receipt_count` | yes | W1 receipts=13 expected=13 |
| `w2_receipt_set` | yes | W2 receipts=['W2-AUTH-01'] |
| `receipt_ids_known` | yes | unknown receipt ids=[] |
| `asset_bytes_identical_to_original` | yes | 22 asset pair(s) compared |
| `manifest_sha_matches_bytes` | yes | 11 oracle manifest entries checked |
| `ovqp_asset_column_matches_manifest` | yes | OVQP 是 rows vs manifest W1 copied set |
| `ovqp_kind_matches_z1_kind` | yes | 13 W1 kinds compared (02_OVQP vs Z1 03): {'W1-HOST-01': 'POS', 'W1-HOST-02': 'NEG', 'W1-HOST-03': 'NEG', 'W1-HERMES-01': 'POS', 'W1-ABI-01': 'NEG', 'W1-ABI-02': 'NEG', 'W1-SEC-01': 'SEC', 'W1-API-01': 'POS', 'W1-R3-01': 'POS', 'W1-R3-02': 'NEG', 'W1-R3-03': 'NEG', 'W1-R3-04': 'EDGE', 'W1-R3-05': 'NEG'} |
| `b0_oracle_kind_matches_z1_kind` | yes | 9 copied W1 oracle kinds vs Z1 kinds |
| `b0_oracle_kind_matches_z2_kind` | yes | 2 copied W2 oracle kinds vs Z2 kinds |
| `reference_oracle_kind_matches_original` | yes | reference-only oracle kinds={'W1-HOST-01': 'POS', 'W1-HERMES-01': 'POS', 'W1-R3-02': 'NEG', 'W1-R3-04': 'EDGE', 'W2-DEV-01': 'POS', 'W2-DEV-02': 'NEG', 'W2-OPS-01': 'POS', 'W2-OPS-02': 'NEG', 'W2-EFFECT-01': 'NEG', 'W2-RUNNER-01': 'NEG', 'W2-R3-01': 'POS', 'W2-R3-02': 'NEG', 'W2-R3-03': 'NEG', 'W2-R3-04': 'EDGE'} |
| `z1_case_count` | yes | Z1 cases=13 case_count=13 |
| `z2_case_count` | yes | Z2 cases=12 case_count=12 |
| `b0_target_case_ids` | yes | target_case_ids=11 copied=11 |
| `reference_only_have_no_assets` | yes | reference-only=['W1-HOST-01', 'W1-HERMES-01', 'W1-R3-02', 'W1-R3-04'] |
| `realization_preserves_executable_false` | yes | realization oracles=[('W1-API-01', False), ('W1-R3-01', False)] |
| `no_fail_verdict` | yes | FAIL=0 |
| `equation_sums` | yes | 8+2+4 vs 9+1+4 |
| `run_summary_case_counts` | yes | run_summary={'total': 14, 'pass': 8, 'realization_pass': 2, 'fail': 0, 'partial': 0, 'not_run': 4} computed=total:14 pass:8 realization_pass:2 not_run:4 fail:0 |

### 5.1 Mismatches / notes

- **[INFO]** `ovqp_wording_executable_false` — 02_OVQP 1.1 says the original executable=false is kept unchanged. In the actual bytes, executable=false only for ['W1-API-01', 'W1-R3-01'] (PLANNED_NOT_EXECUTED); the other 7 copied oracles are executable=true. No byte drift: every B0 asset equals its Z1/Z2 original, so 'unchanged' is true but 'all non-executable' is not.

## 6｜Notes

- Case receipts only; no product PASS is claimed.
- 02_OVQP section 3 (C layer) remains NOT_EXECUTED; this script does not fill it.
- Original oracle executable=false is shown per case and left unchanged.
- W1 13, W2 12 and B0 baseline counts are separate namespaces and are never merged.

