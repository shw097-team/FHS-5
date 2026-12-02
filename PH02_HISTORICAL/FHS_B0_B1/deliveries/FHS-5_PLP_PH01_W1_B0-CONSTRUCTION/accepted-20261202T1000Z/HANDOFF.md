# FHS-5 W1 B0 — ACCEPTED HANDOFF

## 契約

- B0-MP r3：`R\deliveries\FHS-5_PLP_PH01_W1_B0-MP\r3-adopted-20261202`
- B1-MP r1：`R\deliveries\FHS-5_PLP_PH01_W1_B1-MP\r1-adopted-20261202`
- 本交付：`R\deliveries\FHS-5_PLP_PH01_W1_B0-CONSTRUCTION\accepted-20261202T1000Z`

## 接收命令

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

預期：`verified=true`、`remaining_count=113`、`V_B0_count=15`、8/8 counter true。

## 本輪已接受

- W1-API-01：四 API、span、三 identity、zero write
- W1-R3-01：5／26／13／13 全 hash match
- W1-HOST-01：七階段、fresh consume、readback_at
- Q1–Q8：見 `C_H.json`

## 下一輪

1. 只做 B1 r1 的 81 remaining atoms，逐 op entry／preflight／expected；不重派 B0。
2. W2 effect 需 Original Issuer 的 ISSUED grant；S5／W3／W4／Release 各自原 Owner。
3. PH02 28 atoms 只在真 Host entry／raw／Owner 恢復後重資格。
4. 不改 r6 payload、Oracle、fixture、Z1／Z2。

## 限制

Checker／Consumer 是 functional / process-separated，不是 distinct human principal；本交付不宣 external independent acceptance。
