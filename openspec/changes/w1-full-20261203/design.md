# Design

## Full R/V/I

`R_required` = 67 ECP IDs from the original W1 closure matrix + 13 cases.
`V_B0` = only `W1-API-01` and `W1-R3-01` (actual B0 case receipts).
`V_existing` = 0 (retired FHS evidence cannot be reused).
`I` = 0 (new candidate identity).
`B1_min` = 78.

## Matrix

- `B0_LOCAL_MAP`: 47 ECP rows mapped to a real B0 receipt; explicitly not
  subtracted from B1_min.
- `BUILD_FIRST`: 11 rows requiring a real entry/expected/Oracle.
- `NOT_ADMITTED_EXTERNAL_HOST`: 4 rows (ChatGPT/Hermes Host/SoD).
- `NOT_ADMITTED_PROTECTED_EFFECT`: 5 rows (W2/Issuer).

## Acceptance

B0 is `SCOPED_B0_QUALIFIED_NOT_ACCEPTED_FINAL` until the full B1_min is closed.
The independent checker/consumer receipts remain local verification, not an
external independent principal.

## W2

The fresh W2 consumer reads `W1/W1-MP/00_ORSP.md`, B0 status and full B1_min,
and records `NOT_ADMITTED_W1_NOT_FULL` with `effect_applied=false`.
