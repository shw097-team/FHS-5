# W1-MP 00 — ORSP / scoped closeout

`FHS5-PLP/PH01/W1/MP` · `r1-20261203` · **`W1_SCOPED_STOP`**

## Status

- B0: `SCOPED_B0_QUALIFIED` but **not final accepted**; main-path acceptance is withheld.
- B1: full R/V/I inventoried from 67 ECP + 13 cases; first real admission `W1-R3-02`.
- R=80; V_B0=2; V_existing=0; I=0; B1_min=78.
- W1 full wave is **not** claimed. External Host/SoD and protected-effect items remain blocked.

## Blocking classes

- `B0_LOCAL_MAP`: 47 ECP rows mapped to a real B0 receipt; not subtracted from B1_min.
- `BUILD_FIRST`: 11 ECP rows requiring a real recipe.
- `NOT_ADMITTED_EXTERNAL_HOST`: 4 rows.
- `NOT_ADMITTED_PROTECTED_EFFECT`: 5 rows.

## Claim ceiling

No W1 full wave, PH01 completion, W2 protected effect, S5, W3/W4, Release,
or external independent acceptance.
