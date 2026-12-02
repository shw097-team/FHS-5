# B1-MP r1 受影 AsBuilt delta

來源：`B1MP-ADOPT-20261202-R1`

| 位置 | 現文摘要 | 最小替代 | 保留 |
|---|---|---|---|
| 00 §2 | B1_min 83 為 live | 標「PROVISIONAL_PENDING_B0_REQUALIFICATION；若 B0 V_existing 不成立，B1_min 回到 86。」 | 原 101／100／14／3／83 推導 |
| 00 §4 | 首批 5 ops | 保留 5；加「R3-02／R3-04 已 probe PASS 但 `IMPLEMENTED_NOT_ADMITTED`；`PENDING_ADMISSION.json`。」 | 原 5-op admission |
| 02 §2 | 131／114／17 作固定 | 改「只作 regression；live 由 R/V/I 重算；per-op 准入。」 | 原公式 |
| RVI SOD row | distinct Checker／Consumer principal | 改「functional Checker／Consumer separation；原政策要求 distinct 者仍 CR_OPEN。」 | B1 83、PH02 28 |

## 不改

- 原 63 ECP／2 cases 分母、PH02 28、other-wave 17、5-op admission 的 exact entries。
