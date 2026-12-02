# B0 ECP Ledger — FHS-5 W1

Generated (UTC): `2026-12-01T11:05:04+00:00`  
Matrix: `C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\b0-r2-20261201\W1\evidence\10_W1_ECP_TQAEP_CLOSURE_MATRIX.json`  
Run id: `W1-EXEC-20261124-01` · claim ceiling: `AUTHOR_DESIGN_ONLY`

## Denominator and interpretation

**Denominator: 67 ECP rows** (read: 67; DEV 38 + OPS 29). All counts below use this explicit denominator.

- Structural presence in the Z1 source files is NOT product execution.
- A declared row, a matched id, or a CLOSED_* author_status is NOT a PASS claim.
- This ledger makes no PASS/validation/execution claim of any kind.
- observed/observed_state is expected to be absent on every row; any presence is reported explicitly.

## Summary

| Metric | Value |
|---|---|
| Total ECP rows (denominator) | 67 / 67 |
| DEV count | 38 |
| OPS count | 29 |
| Rows with `observed`/`observed_state` field | 0 |
| Rows whose id is literally in Z1 sources | 67 / 67 |
| Rows whose id is NOT in Z1 sources | 0 |

### Count by author_status

| author_status | Count |
|---|---:|
| CLOSED_AUTHOR_LOCAL | 38 |
| CLOSED_WITH_NAMED_HOLD | 2 |
| ORIGINAL_DOMAIN_HOLD | 27 |

### Count by original_domain

| original_domain | Count |
|---|---:|
| NOT_APPLICABLE | 40 |
| REQUIRED | 27 |

### Ids not found in Z1 sources

_None — all 67 ids appear literally in the Z1 sources._

### Sources

| Source | Path | SHA-256 |
|---|---|---|
| Matrix | `C:\\Projects\\Agent_Workspace\\FHS-5_Workspace\\worktrees\\b0-r2-20261201\\W1\\evidence\\10_W1_ECP_TQAEP_CLOSURE_MATRIX.json` | `729fdaae6c249a21b3c38a6688c973d7ad88baa6404775b3a36d5ef9f2db452b` |
| Z1 DEV | `C:\\Projects\\Agent_Workspace\\FHS-5_Workspace\\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\\01_BODY\\FHS-5_PLP_W1_NATIVE_FIRST\\01_W1_DEV_ECP.md` | `6e1652cd14a0b5a278690ed45d50ec7c9b8b5a80b0629e4b65af27828ba2664a` |
| Z1 OPS | `C:\\Projects\\Agent_Workspace\\FHS-5_Workspace\\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\\01_BODY\\FHS-5_PLP_W1_NATIVE_FIRST\\02_W1_OPS_ECP.md` | `7bb35da7276de8e552fd8f7a315cd704495b77eb1401f8ddde65452658255ecd` |
| Z1 manifest | `C:\\Projects\\Agent_Workspace\\FHS-5_Workspace\\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\\01_BODY\\FHS-5_PLP_W1_NATIVE_FIRST\\05_W1_SOURCE_MANIFEST.json` | `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc` |

## ECP rows (1–67)

| # | id | requirement | author_status | original_domain | evidence | observed? | Z1 declaration |
|---:|---|---|---|---|---|---|---|
| 1 | `DEV-APP-01` | Applicability | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:126 |
| 2 | `DEV-EFF-01` | Effect tokens | CLOSED_WITH_NAMED_HOLD | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:127 |
| 3 | `DEV-PRE-01` | Precondition 1 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:128 |
| 4 | `DEV-PRE-02` | Precondition 2 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:129 |
| 5 | `DEV-PRE-03` | Precondition 3 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:130 |
| 6 | `DEV-PRE-04` | Precondition 4 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:131 |
| 7 | `DEV-PRE-05` | Local toolchain/output root | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:132 |
| 8 | `DEV-WS-01` | WriteSet item 1 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:133 |
| 9 | `DEV-WS-02` | WriteSet item 2 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:134 |
| 10 | `DEV-WS-03` | WriteSet item 3 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:135 |
| 11 | `DEV-WS-04` | WriteSet item 4 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:136 |
| 12 | `DEV-PROH-01` | Prohibition 1 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:137 |
| 13 | `DEV-PROH-02` | Prohibition 2 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:138 |
| 14 | `DEV-PROH-03` | Prohibition 3 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:139 |
| 15 | `DEV-PROH-04` | Prohibition 4 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:140 |
| 16 | `DEV-OP-01` | Live RepoContext | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:141 |
| 17 | `DEV-OP-02` | Preimage SHA | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:142 |
| 18 | `DEV-OP-03` | Write only WriteSet | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:143 |
| 19 | `DEV-OP-04` | Original callable POS/NEG | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:144 |
| 20 | `DEV-OP-05` | Postimage/diff/test raw | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:145 |
| 21 | `DEV-OP-06` | Receiver readback | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:146 |
| 22 | `DEV-ADP-01` | Adapter boundary 1 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:147 |
| 23 | `DEV-ADP-02` | Adapter boundary 2 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:148 |
| 24 | `DEV-ADP-03` | Adapter boundary 3 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:149 |
| 25 | `DEV-ADP-04` | Adapter boundary 4 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:150 |
| 26 | `DEV-POST-01` | Postcondition 1 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:151 |
| 27 | `DEV-POST-02` | Postcondition 2 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:152 |
| 28 | `DEV-POST-03` | Postcondition 3 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:153 |
| 29 | `DEV-POST-04` | Postcondition 4 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:154 |
| 30 | `DEV-POST-05` | Postcondition 5 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:155 |
| 31 | `DEV-RB-01` | Readback 1 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:156 |
| 32 | `DEV-RB-02` | Readback 2 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:157 |
| 33 | `DEV-RB-03` | Readback 3 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:158 |
| 34 | `DEV-RB-04` | Readback 4 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:159 |
| 35 | `DEV-IDEM-01` | Idempotency/retry/recovery 1 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:160 |
| 36 | `DEV-IDEM-02` | Idempotency/retry/recovery 2 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:161 |
| 37 | `DEV-IDEM-03` | Idempotency/retry/recovery 3 | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:162 |
| 38 | `DEV-PERM-01` | No DEV grant | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 01_W1_DEV_ECP.md:163 |
| 39 | `OPS-APP-01` | Applicability | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:108 |
| 40 | `OPS-EFF-01` | Host effect tokens | CLOSED_WITH_NAMED_HOLD | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:109 |
| 41 | `OPS-PRE-01` | Precondition 1 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:110 |
| 42 | `OPS-PRE-02` | Precondition 2 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:111 |
| 43 | `OPS-PRE-03` | Precondition 3 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:112 |
| 44 | `OPS-PRE-04` | Precondition 4 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:113 |
| 45 | `OPS-PRE-05` | Receiver ABI described | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:114 |
| 46 | `OPS-CON-01` | ChatGPT | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:115 |
| 47 | `OPS-CON-02` | Codex | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:116 |
| 48 | `OPS-CON-03` | Hermes | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:117 |
| 49 | `OPS-OP-01` | Host operation 1 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:118 |
| 50 | `OPS-OP-02` | Host operation 2 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:119 |
| 51 | `OPS-OP-03` | Host operation 3 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:120 |
| 52 | `OPS-OP-04` | Host operation 4 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:121 |
| 53 | `OPS-OP-05` | Host operation 5 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:122 |
| 54 | `OPS-OP-06` | Host operation 6 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:123 |
| 55 | `OPS-POST-01` | 7-stage row per host | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:124 |
| 56 | `OPS-POST-02` | Evidence class only | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:125 |
| 57 | `OPS-POST-03` | Independent consumed | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:126 |
| 58 | `OPS-POST-04` | Hermes 3 child rows | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:127 |
| 59 | `OPS-POST-05` | No install/service raw | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:128 |
| 60 | `OPS-RB-01` | Container probe | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:129 |
| 61 | `OPS-RB-02` | Host readback | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:130 |
| 62 | `OPS-REC-01` | Host recovery 1 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:131 |
| 63 | `OPS-REC-02` | Host recovery 2 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:132 |
| 64 | `OPS-REC-03` | Host recovery 3 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:133 |
| 65 | `OPS-REC-04` | Host recovery 4 | ORIGINAL_DOMAIN_HOLD | REQUIRED | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:134 |
| 66 | `OPS-STOP-01` | Stop scope | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:135 |
| 67 | `OPS-RESUME-01` | Typed resume predicate | CLOSED_AUTHOR_LOCAL | NOT_APPLICABLE | 03_DEV_ECP.md / 04_OPS_ECP.md | no | 02_W1_OPS_ECP.md:136 |

> Structural presence only. A row being declared in the Z1 pack, or carrying a `CLOSED_*` author_status, does not demonstrate product execution and is not a PASS.
