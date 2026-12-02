# Generic-only 受影 delta（PH-D02 S-C／PH-D04）

`PH01-GENERIC-20261202-01` · authority `OWNER-AUTH-20261202-01`

## 裁決

- PH-D02 由 S-B 改採 **S-C Generic-only**。
- PH-D04 擴大至全部舊原域專用承載退出 PH01；FHS/SBL/3LM/HGK/Fabric 及重複 Native 能力的自有 Runtime/Harness/Reader/Registry 不再屬有效主路。
- 舊項保留 original ID、來源、歷史、恢復條件，移 PH02；不得改名保留、隱性依賴或 fallback。
- **修正：** Generic-only 是替換承載，不取消 PH01 產品價值；`PH02_HISTORICAL/PH01_GENERIC_SPIKE` 合成 spike 已降 PH02。原 PH-O01..06、五方、W1 C1-C8 由 `deliveries/FHS-5_PLP_PH01_PLP_RESTORE_20261202/VALUE_BASELINE.json` 恢復。

## 有效主路

| 層 | 內容 |
|---|---|
| 產品 | 原 PLP 必要結果，使用 Native/成熟工具；非 `PH02_HISTORICAL/PH01_GENERIC_SPIKE` 合成產品 |
| 狀態 | B0 `BLOCKED_INPUT / PARTIAL_SCOPED`；B1 `NOT_ADMITTED` |
| 依據 | `deliveries/FHS-5_PLP_PH01_PLP_RESTORE_20261202/VALUE_BASELINE.json`、`EQUIVALENCE_MATRIX.json` |

## 上游受影

| 文件 | 受影 |
|---|---|
| GEN4 §04.2 | PH-D02/04 由 FHS/原域承載改 Generic-only；舊承載 PH02 |
| ADR §5.2.6 | B1 只針對 Generic contract；舊 138/83 不再 live |
| PH01 §02.3–5 | PH01 產品主路改 `PH02_HISTORICAL/PH01_GENERIC_SPIKE`；舊 FHS 為歷史 |
| W0-MP §07.2 | W0 FHS P8/H01-H10 不再作 Generic B0 前件 |
| W1M §01.4/§08.3/§09.5 | W1 FHS 138 atoms、63 ECP、host facade 移 PH02 |
| B0-MP r3 | FHS B0 接受改 PH02_HISTORICAL；Generic B0 另收據 |
| B1-MP r1 | FHS B1 RVI 改 PH02_HISTORICAL；Generic B1 RVI 另收據 |

## 保留

- 歷史接受、Oracle、raw、LastGood、原 ID 與恢復條件。
- PH-D03 protected effects 的 distinct principal／exact grant。
- 不新造 Runtime/Registry/DMP。
