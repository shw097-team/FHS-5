# FHS-5_PLP_PH01_W1_B0-MP — r2-adopted-20261130

B0 施工包文件定案：`ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION`。
本目錄只含 B0 document contract 與其證據；產品 ABI／canonical 仍原六檔，產品 effect 未授。

## 正文

- `FHS-5_PLP_PH01_W1_B0-MP/00_ORSP_INDEX.md`
- `FHS-5_PLP_PH01_W1_B0-MP/01_RECP.md`
- `FHS-5_PLP_PH01_W1_B0-MP/02_OVQP.md`
- `FHS-5_PLP_PH01_W1_B0-MP/03_START_THIN_PROMPT.md`（下一輪施工入口）
- `FHS-5_PLP_PH01_W1_B0-MP/04_SOURCE_MANIFEST.json`
- `FHS-5_PLP_PH01_W1_B0-MP/assets/`（22 件）

## 證據

- `FHS-5_PLP_PH01_W1_B0-MP/FHS-5_PLP_PH01_W1_B0-MP_EVIDENCE/E01_原義衝突暨修補追溯.md`
- `FHS-5_PLP_PH01_W1_B0-MP/FHS-5_PLP_PH01_W1_B0-MP_EVIDENCE/E02_檢測驗收暨主用宣達.md`
- logs／tools 同目錄

## 採納／rollback

- `ADOPTION_RECEIPT.json`（外置；不含自身 commit）
- `PREIMAGE_SHA256.txt`（原版五檔 hash；原 bytes 在 run 目錄 `input_snapshot/`，不隨 repo 提交）
- 舊版 `r1-candidate-20261130` 04 `e8384c90…`；可回復

## 狀態

`DOC_CHECK=PASS_FRESH`；`CONSTRUCTION_READINESS=READY_FOR_B0_CONSTRUCTION`（C2／C1 selector 直接；C3／C4／C5／C8 build-first）；`B0_PRODUCT_EXECUTION=NOT_EXECUTED`；`INDEPENDENT_ACCEPTANCE=NOT_CLAIMED`；`RELEASE=NOT_CLAIMED`。

## ZIP（本機 run 目錄，不進 repo）

- `FHS-5_PLP_PH01_W1_B0-MP_FINAL_r2-adopted-20261130.zip`
- `FHS-5_PLP_PH01_W1_B0-MP_EVIDENCE_r2-adopted-20261130.zip`
