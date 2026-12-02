# Owner／Publisher 一次性決策請求（r6 acceptance round）

本文件由 CODEX Native 主代理提出，**未簽署**。

## 身分

- B0 final：`r6-final-20261202T0355Z` / `e915c72`
- payload：`fcfbc9d5c263e5cbeb56a3a1c97dddc88c5ab5b9f5e5fe034d2a120413833bca`
- B1-MP candidate：`df5459780de3394fc2ce87dd5056e13ac94578e0c9d5d6631b24c7077bab1abe`
- B1 true remaining：**131**（NOW 114／LATER 17）
- B1 union R：**148 total／146 applicable／2 N/A**

## 1｜B0 原接受

請 Case Owner／distinct Checker／Consumer 對 `B0_ACCEPTANCE_RECEIPT.json`
簽署接受／拒絕。未簽前維持 `PARTIAL_SCOPED／NOT_ADMITTED`。

## 2｜PH-D

請對 `PH_D_REGISTER.json` 的 PH-D01／02／04／07 作採納或拒絕。
未採納仍為 `DEFER_CANDIDATE`；PH-D03/05/06/08 不封存。

## 3｜B1 A5／A6

- A5：對同一 aggregate 作語義核；採用 `B1_TRUE_REMAINING.json` 的
  **148 total／146 applicable／131 remaining**，不接受 `146／144`。
- A6：只在 A5 PASS 後，對 B1_NOW **114** 作受界施工准入。
- B1_LATER 17、W2 effect、S5、W3/W4、Release 排除。

未取得 A6 前：B1-MP `CANDIDATE_NOT_ADOPTED`、B1 construction `NOT_ADMITTED`。

## 4｜12 ACC crosswalk

`B1_ACC_CROSSWALK.json` 保留 M1 `W1-ACC-01..12` 與 Z1
`W1-A01..06`／`W1-CODEX-01..06` 的雙視角，不合成 24 個新分母。

## 5｜簽署

- Case Owner：____________________
- Checker principal：_____________
- Consumer principal：____________
- PH-D Owner：___________________
- B1 A5：________________________
- B1 A6：________________________
- Publisher：____________________
- 日期：________________________
