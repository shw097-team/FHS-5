# Generic-only W1 B0-MP 3+2 — RECP

## Entry

```powershell
python -m plp_generic.run_b0 --out <fresh-empty-directory>
```

The runner writes only under `--out`. The source packs, W0 history,
and PH02 carriers are read-only.

## O-A..O-G

| Op | Actual entry | Expected | Raw |
|---|---|---|---|
| C1 W0/P8 | `plp_generic.run_b0 --through q1` | 44 items / 863 checks | `q1/` |
| C2 TPM/Reviewer | `plp_generic.tpm` | 3 SPEC / 4 contracts / 5 views / findings | `q2/` |
| C3 Bridge | `plp_generic.bridge` | four APIs / full clauses / spans | `q3/` |
| C4 Guide | `plp_generic.guide` | two modes / nine keys / two periods | `q4/` |
| C5 parity/LastGood | `plp_generic.run_b0 --through q5` | crosswalk / parity / rollback | `q5/` |
| C6 Host | `plp_generic.host` | seven stages / second pack | `q6/` |
| C7 OFF/ON | stdlib OFF + Bridge ON | parity / security / recovery | `q7/` |
| C8 consumer | `plp_generic.consumer` | fresh process / readback | `q8/` |

## Write set and security

- Product write set: the new `--out` directory and the delivery directory.
- Canonical source write set: empty.
- Static write scan: no write calls in `pack.py`, `bridge.py`, `strict.py`.
- Negative cases: wrong pin, path escape, UNC, ADS, duplicate JSON, oversize,
  scope mismatch, false authority, cross-host source-set mismatch.

## PC10

- Open FirstFail: none in the final run.
- Reviewer findings F-001/F-002 are resolved by `WP_A/REALIZATIONS.json`
  without changing original fixture or oracle bytes.
- No retry of a valid same-position evidence was performed.
