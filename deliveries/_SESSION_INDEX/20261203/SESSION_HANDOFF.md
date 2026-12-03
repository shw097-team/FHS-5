# W1 session handoff — 2026-12-03

## Current state

- Branch: `codex/w1-b0-r2-20261201`
- Base head: `2e25b78a0bff1568a7770ef52ff5349a2c425307`
- B0: `SCOPED_B0_QUALIFIED_NOT_ACCEPTED_FINAL` (candidate, not primary)
- W1: `W1_SCOPED_STOP`
- Full R/V/I: R=80, V_B0=2, V_existing=0, I=0, **B1_min=78**
- Matrix: 47 `B0_LOCAL_MAP`, 11 `BUILD_FIRST`, 4 `NOT_ADMITTED_EXTERNAL_HOST`, 5 `NOT_ADMITTED_PROTECTED_EFFECT`
- First admission: `W1-R3-02` (`HOST_PENDING`, `effect_applied=false`)
- W2: `NOT_ADMITTED_W1_NOT_FULL`

## Read first

1. `deliveries/_SESSION_INDEX/20261203/SESSION_INDEX.json`
2. `deliveries/_SESSION_INDEX/20261203/PROMOTION_AUDIT.json`
3. `deliveries/FHS-5_PLP_PH01_W1_B0-GENERIC_20261203/W1/W1-MP/00_ORSP.md`
4. `.../W1/RVI_FULL.json`
5. `.../W1/CONSTRUCTION_MATRIX.json`
6. `.../B0/acceptance.json`
7. `.../W2/W2_MINIMAL_CONSUMER.json`

## Next work

- 11 `BUILD_FIRST` ECP rows: implement real entry/expected/Oracle; do not use fixtures as PASS.
- 4 external Host/SoD rows: real ChatGPT/Hermes with a distinct principal.
- 5 protected-effect rows: W2/Issuer exact grant, not W1.
- `W1-ABI-01/02`, `W1-R3-03/04/05`: close the real predicates.
- Then recompute full B1_min; only when B1_min=0 may B0 be finally accepted.

## PC10

- Do not re-run valid B0 same-position evidence.
- Do not use fixed R=11/B1_min=9.
- Do not convert `B0_LOCAL_MAP` into PASS credit; it is not subtracted from B1_min.
- Do not self-sign external independent acceptance.

## Delivery hygiene

- The delivery is candidate, not primary; `PRIMARY_LAYER.json` has `primary_product=null`.
- The delivery `DELIVERY_MANIFEST.json` is the main manifest for this candidate.
- Session tooling is under `TOOLS/`; source verification and audit receipts are under `EVIDENCE/`.
- `B0_WORK/` scratch was removed after its remaining receipt was copied to `HANDOFF/`.
