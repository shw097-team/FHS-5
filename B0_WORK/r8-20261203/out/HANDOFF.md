# W1 B0 / B1 Handoff — r8

1. Read `CLOSEOUT.md`, `CH.json`, `SEAL.json`, `LASTGOOD.json`, `RESTORE_READBACK.json`.
2. Read `b1/pack/00_ORSP_INDEX.md`, `01_RECP.md`, `02_OVQP.md`, `03_START_THIN_PROMPT.md`.
3. Re-run `python -B -m r8b0.run all --out <fresh> --fresh` from the r8 package.
4. First B1 operation: `W1-O1/W1-HOST-01`; entry `python -B -m r8b0.host01`.
5. Do not execute W2 protected effect, S5, W3/W4, or Release.

Claim ceiling: `SCOPED_B0_QUALIFIED` + B1 contract/first admission; no W1 full.
