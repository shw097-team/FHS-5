# PH01 value restoration handoff

## 本輪結論

- `PH02_HISTORICAL/PH01_GENERIC_SPIKE` 合成產品 → PH02_HISTORICAL_SPIKE；其 B0/B1 資格撤回。
- 原 PH-O01..06、五方功能、W1 C1-C8、W2/W3/W4 原義恢復。
- B0 `BLOCKED_INPUT / PARTIAL_SCOPED`；B1 `NOT_ADMITTED`；B1_min `UNRESOLVED`。

## 工程衛生

- 已將 FHS B0/B1、W1、G3、FHS deliveries 與 OpenSpec change 實體移入 `PH02_HISTORICAL/`。
- 合成 `PH01_GENERIC` 移入 `PH02_HISTORICAL/PH01_GENERIC_SPIKE/`。
- active restore 移入 `deliveries/FHS-5_PLP_PH01_PLP_RESTORE_20261202/`。
- `deliveries/PRIMARY_LAYER.json` 明確記錄：目前無 primary product、無候選、無可棄；main 不應合併歷史 spike。
- hygiene commit：`e93365ddf6366c22fa7ba1b8fdc5a3339e6911a0`；以 `-text` 固定 PH02/restore exact bytes，SEAL 驗證 0 bad。

## 新 SESSION 入口

1. `deliveries/_SESSION_INDEX/CURRENT.json`
2. `deliveries/_SESSION_INDEX/20261202_restored/SESSION_INDEX.json`
3. `deliveries/PRIMARY_LAYER.json`
4. `PH02_HISTORICAL/INDEX.json`
5. `deliveries/FHS-5_PLP_PH01_PLP_RESTORE_20261202/{VALUE_BASELINE,B0_RESTORED_STATUS,B1_RESTORED_STATUS,EQUIVALENCE_MATRIX}.json`

## 交接狀態

- 無 primary product 可合併 main；B0 `BLOCKED_INPUT`、B1 `NOT_ADMITTED`。
- 下一步唯一輸入：指定真實、非原域、具使用價值的 PLP 需求／來源／consumer。
- 不恢復舊 FHS Runtime；不得把 PH02 歷史或合成 spike 升格。

## 真 blocker

未指定真 non-original-domain 產品 need/source；不得另造範例產品。

## 下一步

Owner/設計指定真實需求／來源／consumer，再以 Native/成熟工具跑五方與 C1-C8；不恢復舊 FHS Runtime。

## 不宣

B0 qualified、B1 admission、W1 全波、PH01 完成、protected effect、S5、Release。
