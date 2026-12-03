# W1 B0 / B1 Handoff — r8

1. Read `CLOSEOUT.md`, `CH.json`, `SEAL.json`, `LASTGOOD.json`, `RESTORE_READBACK.json`.
2. Read `b1/pack/00_ORSP_INDEX.md`, `01_RECP.md`, `02_OVQP.md`, `03_START_THIN_PROMPT.md`.
3. Re-run `python -B -m r8b0.run all --out <fresh> --fresh` from the r8 package.
4. First B1 operation: `W1-O1/W1-HOST-01`; entry `python -B -m r8b0.host01`.
5. Do not execute W2 protected effect, S5, W3/W4, or Release.

Claim ceiling: `SCOPED_B0_QUALIFIED` + B1 contract/first admission; no W1 full.

## Links

- Local run root: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203`
- Closeout: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\CLOSEOUT.md`
- Handoff: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\HANDOFF.md`
- Seal: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\out\SEAL.json`
- LastGood: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\out\LASTGOOD.json`
- B1 RVI: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\out\b1\RVI.json`
- B1 pack: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\out\b1\pack`
- Remote closeout: https://github.com/shw097-team/FHS-5/blob/8d47bd4cf731cd062eecac7337313b6203a98d67/B0_WORK/r8-20261203/CLOSEOUT.md
- Remote handoff: https://github.com/shw097-team/FHS-5/blob/8d47bd4cf731cd062eecac7337313b6203a98d67/B0_WORK/r8-20261203/HANDOFF.md
- Remote run index: https://github.com/shw097-team/FHS-5/blob/8d47bd4cf731cd062eecac7337313b6203a98d67/B0_WORK/r8-20261203/RUN_INDEX.json

## Links

- Local run root: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203`
- Closeout: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\CLOSEOUT.md`
- Handoff: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\HANDOFF.md`
- Seal: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\out\SEAL.json`
- LastGood: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\out\LASTGOOD.json`
- B1 RVI: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\out\b1\RVI.json`
- B1 pack: `C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r8-20261203\out\b1\pack`
- Remote closeout: https://github.com/shw097-team/FHS-5/blob/codex/w1-b0-mp-r8-20261203/B0_WORK/r8-20261203/CLOSEOUT.md
- Remote handoff: https://github.com/shw097-team/FHS-5/blob/codex/w1-b0-mp-r8-20261203/B0_WORK/r8-20261203/HANDOFF.md
- Remote run index: https://github.com/shw097-team/FHS-5/blob/codex/w1-b0-mp-r8-20261203/B0_WORK/r8-20261203/RUN_INDEX.json
