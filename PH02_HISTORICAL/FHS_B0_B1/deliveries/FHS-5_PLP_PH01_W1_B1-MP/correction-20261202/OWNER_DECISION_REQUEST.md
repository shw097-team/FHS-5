# Owner／Publisher 一次性決策請求（r6 final）

本文件由 CODEX Native 主代理提出，**未簽署、未代替任何 Owner**。

## 0｜候選身份

- B0 r6 final：`r6-final-20261202T0355Z`
- B0 payload：`fcfbc9d5c263e5cbeb56a3a1c97dddc88c5ab5b9f5e5fe034d2a120413833bca`
- B0 技術狀態：`PARTIAL_SCOPED`
- Independent acceptance：`NOT_ADMITTED`
- B1-MP candidate：`df5459780de3394fc2ce87dd5056e13ac94578e0c9d5d6631b24c7077bab1abe`，`CANDIDATE_NOT_ADOPTED`
- B1 對帳：見 `B1_RECEIPT_RECONCILIATION.json`

## 1｜B0 原接受（Case Owner／distinct Checker／Consumer）

請求：

- 指定 distinct Checker／Consumer principal。
- 對同一 r6 final 的 `c3/w1_api01_realization.json`、`c6/host_stages.json`、
  `c7/off_on.json`、`c8/w2_read.json` 作接受／拒絕。
- 三個 realization（W1-API-01／W1-R3-01／W1-HOST-01）逐原義裁決。

未完成前：`SCOPED_B0_QUALIFIED` 不得升格，維持 `PARTIAL_SCOPED／NOT_ADMITTED`。

## 2｜PH-D 封存裁適

請求採納或拒絕以下 `DEFER_CANDIDATE`：

- PH-D01 其他 Host 完整適配（14 cells＋9 child／Hermes）
- PH-D02／04 Legacy／FHS／3LM／HGK／Fabric／SBL 承載
- PH-D07 15 檔 projection／全量雙 ABI
- 非必要額外 Reader／Registry

未採納前仍為 `DEFER_CANDIDATE`，不是已生效 defer；必要安全與真接受不移除。

## 3｜B1-MP A5／A6

請求：

- A5：對同一 aggregate `df5459780de3394fc2ce87dd5056e13ac94578e0c9d5d6631b24c7077bab1abe` 作語義核，並使用
  `B1_RECEIPT_RECONCILIATION.json` 的正確算術（146／146 或 148／146），
  不接受原 `146／144`。
- A6：僅在 A5 PASS 後，對 `B1_NOW 114` 作受界施工准入；排除 W2 effect、
  S5、W3／W4、R16、獨立接受、Release。

未取得 A6 前：B1-MP 保持 `CANDIDATE_NOT_ADOPTED`，B1 施工 `NOT_ADMITTED`。

## 4｜發布

- 本地 commit：`e915c72f19763b5104193e96e4b7c576d0ab2265`
- 遠端 branch head：`afaafafff6e7b69cc3e0e54cc7742dd508893148`
- bundle：`R\B0_WORK\r6-final-e915c72.bundle`
- 現況：push 因無可用認證通道失敗；未繞過政策、未回顯秘密。

請求具權 Publisher 以合法憑證推送同一 commit，或授權指定非回顯憑證通道。

## 5｜簽署

- Case Owner：____________________（接受／拒絕／保留）
- Checker principal：_____________（PASS／FAIL／HOLD）
- Consumer principal：____________（USED／NOT_USED）
- Owner（PH-D／B1 A5-A6）：______（採納／拒絕／保留）
- Publisher：____________________（推送／不推送）
- 日期：________________________
