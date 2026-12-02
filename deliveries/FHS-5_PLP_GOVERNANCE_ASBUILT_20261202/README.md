# 共用治理 AsBuilt（2026-12-02）

本目錄是 GEN4／ADR／PH01／W0-MP／W1M／B0-MP／B1-MP 的受影治理回寫憑據。

- `GOVERNANCE_ASBUILT.md`：單一真源（G-01～G-10）。
- `DELTAS/`：逐文件的受影位置、最小替代、保留項。
- `ASBUILT_ADOPTION.json`：採納、AsBuilt／To-Be、安全 hold。
- `SEAL.json`：本目錄封存。

## 重要邊界

- PH-D02 S-C Generic-only、PH-D04 舊原域退出已採納；但 Generic-only 是替換承載，不取消 PH01 價值。`PH02_HISTORICAL/PH01_GENERIC_SPIKE` 合成 spike 已降 PH02；原 PH-O01..06／五方／W1 C1-C8 由 `deliveries/FHS-5_PLP_PH01_PLP_RESTORE_20261202` 恢復。protected effects 的 principal／ACL 要求**未降低**。
- 功能分立只在原政策允許的範圍成立；process separation／share-mode 不冒充 ACL/principal。
- B0 r6 payload、原 Oracle／fixture、Z1／Z2、LastGood 均保留。
- 不宣 W1 全波、PH01 完成、其他 Host、W2 effect、S5、Release。
