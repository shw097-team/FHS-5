# B1 Contract (3+2) — first admitted remaining operation

## 00 Identity
- subject: `FHS-5_PLP/W1`; scope: `W1-NF-01`; profile: `GENERIC_CODEX_NATIVE_FIRST`
- B0 candidate: `B0-GENERIC-20261203-01`
- R/V/I: `b1/RVI.json`; B1_min=9

## 01 R/V/I
- R_required: 11; V_B0: 2; V_existing: 0; I: 0
- B1_min: W1-ABI-01, W1-ABI-02, W1-HOST-02, W1-HOST-03, W1-R3-02, W1-R3-03, W1-R3-04, W1-R3-05, W1-SEC-01

## 02 First admission
- operation: `W1-R3-02`; expected `HOST_PENDING`
- entry: `python -m plp_generic.b1 --pack <Z1> --expect-manifest <pin> --case W1-R3-02 --out <receipt>`
- observed: `HOST_PENDING`; effect_applied=false

## 03 Evidence
- `b1/receipt.json`, `b1/admission.json`, `b1/RVI.json`, `b1/consumer.json`

## 04 Next
- remaining B1 predicates stay NOT_ADMITTED; W2/W3/W4 protected effect untouched
