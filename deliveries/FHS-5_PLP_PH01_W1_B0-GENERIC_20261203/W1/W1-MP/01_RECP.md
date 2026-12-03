# W1-MP 01 — RECP

- Entry: `python -m plp_generic.run_b0 --out <fresh>`
- B1: `python -m plp_generic.b1 --pack <Z1> --expect-manifest <pin> --case W1-R3-02 --out <receipt>`
- Local status counts: {"B0_LOCAL_MAP": 47, "BUILD_FIRST": 11, "NOT_ADMITTED_PROTECTED_EFFECT": 5, "NOT_ADMITTED_EXTERNAL_HOST": 4}
- Write set: new output only; source packs read-only.
- No PH02 imports; no Registry/Scheduler/Runtime server.
- Remaining work is listed in `W1/CONSTRUCTION_MATRIX.json` and `W1/RVI_FULL.json`.
