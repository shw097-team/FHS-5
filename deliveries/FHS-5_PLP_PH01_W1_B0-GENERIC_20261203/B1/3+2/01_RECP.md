# B1 contract — RECP

## Admitted operation

- operation: `W1-R3-02`
- entry: `python -m plp_generic.b1 --pack <Z1> --expect-manifest <pin> --case W1-R3-02 --out <receipt>`
- expected: `HOST_PENDING`
- observed: `HOST_PENDING`
- effect_applied: false
- write set: `B1/receipt.json` only

## Preflight

- pack: `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc`
- fixture: `assets/fixtures/W1-R3-02.json`
- oracle: `assets/oracles/W1-R3-02.json`

## Remaining

- `W1-ABI-01`: NOT_ADMITTED
- `W1-ABI-02`: NOT_ADMITTED
- `W1-HOST-02`: NOT_ADMITTED
- `W1-HOST-03`: NOT_ADMITTED
- `W1-R3-03`: NOT_ADMITTED
- `W1-R3-04`: NOT_ADMITTED
- `W1-R3-05`: NOT_ADMITTED
- `W1-SEC-01`: NOT_ADMITTED
