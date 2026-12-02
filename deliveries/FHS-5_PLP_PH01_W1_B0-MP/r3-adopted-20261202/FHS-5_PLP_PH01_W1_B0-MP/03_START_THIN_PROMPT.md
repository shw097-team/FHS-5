# 03｜B0-MP r3 續工薄 PROMPT

> 已採納 `B0MP-ADOPT-20261202-R3`；只作 B0 結案與 B1 接收，不授 W2 effect／S5／Release。

## 固定身份

- R：`C:\Projects\Agent_Workspace\FHS-5_Workspace`
- S：`C:\Users\user\Downloads\FHS-5`
- B0 actual：`r6-final-20261202T0355Z` / `e915c72`
- payload：`fcfbc9d5c263e5cbeb56a3a1c97dddc88c5ab5b9f5e5fe034d2a120413833bca`
- Z1：`FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY\FHS-5_PLP_W1_NATIVE_FIRST`
- Z2：`…\FHS-5_PLP_W2_NATIVE_FIRST`
- B0-MP r2：`R\deliveries\FHS-5_PLP_PH01_W1_B0-MP\r2-adopted-20261130\FHS-5_PLP_PH01_W1_B0-MP`

## VERIFY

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

預期：`verified=true`、`remaining_count=113`、`V_B0_count=15`、8 個 counter test 全 True。

## READ

1. 本目錄 `00`（active set／PH02）→ `01`（角色／入口／安全）→ `02`（五維）。
2. `accepted-20261202T1000Z` 的 `B0_ACCEPTANCE_RECEIPT.json`、`C_H.json`、`SEAL.json`。
3. B1 r1：`deliveries\FHS-5_PLP_PH01_W1_B1-MP\r1-adopted-20261202\FHS-5_PLP_PH01_W1_B1-MP`。

## 邊界

- 不改 r6 68-member payload、Oracle、fixture、Z1／Z2。
- 不宣其他 Host、W2 effect、S5、W3／W4、Release、W1 全波。
- B1 只依 r1 的 first-batch per-op admission；其餘 83 原子逐項另核。
