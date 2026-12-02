# W1_B0 → B1 Handoff

1. Read `CLOSEOUT.md`, `b0/candidate.json`, `b0/SEAL.json`, `b1/RVI.json`.
2. Re-run `python -m plp_generic.run_b0 --out <fresh>` from this directory to reproduce.
3. B1 next operations are in `b1/RVI.json`; do not treat this batch as B1 full construction.

Claim ceiling: SCOPED_B0_QUALIFIED + one B1 admission; no release/protected effect.
