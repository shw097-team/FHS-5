# 03｜B1 r1 續工薄 PROMPT

> 已採納 `B1MP-ADOPT-20261202-R1`；只作 B1 首批與剩餘 83 atoms，不授 W2 effect／S5／Release。

## 固定身份

- R：`C:\Projects\Agent_Workspace\FHS-5_Workspace`
- B0：`r6-final-20261202T0355Z` / payload `fcfbc9d5…`
- B0 acceptance：`accepted-20261202T1000Z` / `SCOPED_B0_QUALIFIED`
- B1 r1：`R\deliveries\FHS-5_PLP_PH01_W1_B1-MP\r1-adopted-20261202\FHS-5_PLP_PH01_W1_B1-MP`

## VERIFY B0（得 113，不是 131）

```powershell
python -B B0\check\b0_b1_readback.py read `
  --payload-root "R\deliveries\FHS-5_PLP_PH01_W1_B0-CONSTRUCTION\r6-final-20261202T0355Z\B0_PAYLOAD" `
  --expect-manifest-sha256 fcfbc9d5c263e5cbeb56a3a1c97dddc88c5ab5b9f5e5fe034d2a120413833bca `
  --expect-subject FHS-5_PLP/W1 --expect-scope W1-NF-01 `
  --allowed-root "C:\Projects\Agent_Workspace\FHS-5_Workspace" `
  --z1 "R\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY\FHS-5_PLP_W1_NATIVE_FIRST" `
  --z2 "R\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY\FHS-5_PLP_W2_NATIVE_FIRST" `
  --b0-root "R\deliveries\FHS-5_PLP_PH01_W1_B0-MP\r2-adopted-20261130\FHS-5_PLP_PH01_W1_B0-MP"
```

預期：`verified=true`、`remaining_count=113`、`V_B0_count=15`。

## VERIFY B1 R/V/I

讀 `RVI.json`：`R=101／applicable=100／N/A=1／V_B0=14／V_existing=3／I=0／B1_min=83`。

- 不得用 r5 payload 求 131；r5 得 113。
- 不得把歷史 148／146／2、131／114／17 當 live。
- PH02 28、other-wave 17 不計 B1_NOW。

## EXECUTE

只做首批 5 op：API-01、R3-01、HOST-01、functional SoD、W2-DELTA-01 READ。
逐 op 產 raw／receipt；fresh consumer；Case Owner 裁 realization。

其後 81 atoms：先綁 entry／expected，再逐 op 准入；63 ECP 不得批次假勾。
R3-02／R3-04 的 probe 已 PASS，但仍是 `IMPLEMENTED_NOT_ADMITTED`，不得口頭升格。

## STOP

缺 entry／expected／authority、W2 ISSUED、S5 或 Release → 停該 op；同根因 2 次無新材料 PARK；不宣 W1 全波。
