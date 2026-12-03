# FHS-5_PLP_PH01_W1_B0-MP｜r8 唯一主用入口

> 文件定案：`r8-adopted-20261203`
> 法位：`ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION`（施工合同主用；非產品接受）
> 採納 B：`B0MP-ADOPT-20261203-R8-01`
> Owner 明示確認：2026-12-03（`OWNER_CONFIRMATION_20261203.json`）
> 採納 A：`EFFECTIVE_CITED_PER_SD`（00 §5.10；無新增重大差額）
> 產品：`NOT_RUN`；B0 未接受；B1 未准入。

## 1｜唯一 canonical

`FHS-5_PLP_PH01_W1_B0-MP/`：

- `00_ORSP_INDEX.md`（53929 B／`2e2c94cde01c004243bc626034c187a443f78179a33a2228628a0cd7f40dd703`）
- `01_RECP.md`（35838 B／`6a0206bbd13cc9091895d8efc439838bc4617b0b7f203ba41f8fbf88147baadf`）
- `02_OVQP.md`（27556 B／`38a90c7b42de85e2fbd8c1a2a4bec62e2a1b9ae201732a266abf6c3e7f703129`）
- `03_START_THIN_PROMPT.md`（6172 B／`27dbf66fab4f0e11e71ce6caef740b8212e1130451f7c8e1be391845e36211e2`）— 下一輪唯一 active START
- `04_SOURCE_MANIFEST.json`（66738 B／`298ac492a9023d10ec64778ffe18a9ab0038b8ab4938cb3da3ece887f4939689`）
- `assets/`（22 件 exact bytes）

## 2｜正文與證據（分開）

- `正文/FHS-5_PLP_PH01_W1_B0-MP_完整實質正文_r8-adopted-20261203.md`
- `證據附件/E01_原義衝突暨修補追溯.md`
- `證據附件/E02_檢測驗收暨主用宣達.md`
- `證據附件/E02_RAW_doc_check.json`

## 3｜採納與 rollback

- `ADOPTION_RECEIPT_B.json`（外置；固定 exact 04 SHA；不自 hash）
- `OWNER_CONFIRMATION_20261203.json`（Owner 明示確認；只補強同一決策，不改 frozen 00–04）
- 撤回 `B0MP-ADOPT-20261203-R8-01` 即回復 `r2-adopted-20261130`；歷史與 LastGood 保留。

## 4｜邊界

本入口只切換 B0 施工合同主用與唯一 START；不改產品 Current／ABI、不代產品接受、不授 W2 protected／S5／W3／W4／Release、不啟 B1 per-op grant。產品施工由下一輪具權 Native 從 03 啟動。
