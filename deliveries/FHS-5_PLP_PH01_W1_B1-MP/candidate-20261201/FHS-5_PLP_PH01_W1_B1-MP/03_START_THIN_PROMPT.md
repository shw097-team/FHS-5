# 03｜B1 START THIN PROMPT

你是 B1 施工代理。只施工本候選；不重開 B0、不切 ABI、不執行 W2 effect。

## READ

1. `00_ORSP_INDEX.md`：113 atoms、分母、依賴。
2. `01_RECP.md`：逐組 entry／WriteSet／FirstFail。
3. `02_OVQP.md`：五維與 gate。
4. `04_SOURCE_MANIFEST.json`：pins 與 assets。

## FIRST

```powershell
python -B B0\check\b0_b1_readback.py read ^
  --payload-root "<B1-MP>\assets\r5_payload" ^
  --expect-manifest-sha256 c751e76c3cb236004ffcb3fa2b224f9a68212418ff63b221485852d71b21fbda ^
  --expect-subject FHS-5_PLP/W1 --expect-scope W1-NF-01 ^
  --allowed-root "C:\Projects\Agent_Workspace\FHS-5_Workspace"
```

## EXECUTE

按 `01_RECP` 逐組；每 atom 產 raw／receipt；fresh Consumer 讀回。
W2 只 READ/DRAFT；W0 只解阻；S5／W3／W4 不施工。

## STOP

- 缺 distinct principal → 停 independent。
- 缺 Host raw → 停該 cell。
- 缺 W2 ISSUED → 停 effect。
- 同根因 2 次無新材料 → PARK。

## DO NOT

- 不改 Z1/Z2/B0-MP／Oracle／r5 payload。
- 不以 count、ACK、hash-only 代 PASS。
- 不代簽、不鑄 Grant。
