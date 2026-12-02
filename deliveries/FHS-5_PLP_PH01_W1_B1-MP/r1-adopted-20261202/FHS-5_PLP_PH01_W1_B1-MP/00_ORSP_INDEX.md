# 00｜ORSP_INDEX — FHS-5_PLP_PH01_W1_B1-MP r1

`FHS5-PLP/PH01/W1/B1-MP` · `r1-adopted-20261202` · `ADOPTED_FOR_B1_CONSTRUCTION`

> **狀態：** B1 合同已採納；B0 已依 `PH-D03-ADOPT-20261202-01` 恢復 `SCOPED_B0_QUALIFIED`，`V_existing 3` 有效。
> 5-op admission 為受界准入；protected effect 仍 HOLD。

## 1｜身份

| 欄 | 值 |
|---|---|
| 上位 | GEN4 ADR → PH01 → W1M GEN4-r2 → B0-MP r3 → B0 acceptance |
| B0 基線 | `r6-final-20261202T0355Z` / `fcfbc9d5…` / 68 members |
| B0 資格 | `SCOPED_B0_QUALIFIED`；接受 `B0-ACCEPT-20261202-01` |
| 本件 | B1 施工合同；非 W1 全波完成、非 W2 grant、非 Release |
| 採納 | `B1MP-ADOPT-20261202-R1`；authority `OWNER-AUTH-20261202-01` |
| PH-D | `PH-D-ADOPT-20261202-01` |

## 2｜R/V/I（PH-D 後）

| 項 | 值 |
|---|---:|
| R_required total | **101** |
| applicable | **100** |
| reasoned N/A | 1（`HOST:CODEX:Installed` = REASONED_NA_NATIVE_ENTRY） |
| V_B0 identities | 15（14 applicable） |
| V_existing | **3**（W1-API-01／R3-01／HOST-01，B0 同候選 fresh consumer） |
| I | **0**（Z1／Z2 source 未變；r6 只改 code／served evidence） |
| **B1_min** | **83** |
| B1_NOW | **83** |
| B1_LATER | **0** |

歷史候選 **131** 只作 regression；補 7 個 GPT_WORK PH02 後的完整候選為 **138**（union 148／146／2 N/A；NOW 114／LATER 17）。

## 3｜分流

| 分流 | 數量 | 內容 |
|---|---:|---|
| KEEP / remaining | 83 | 63 ECP、2 cases（R3-02／R3-04）、1 SOD、1 W2 READ、5 ACC、5 FUO、6 WP |
| V_existing | 3 | API-01、R3-01、HOST-01 |
| PH02 | 35 | 其他 Host 21（ChatGPT 7＋GPT_WORK 7＋Hermes 7）＋9 child、HERMES-01、OPS-CON-01/03、ACC A03、FUO P06；OPS-POST-04 為 PH02 non-applicable |
| other wave | 17 | W2 effect 10、W0 HOLD 4、W3、W4、S5 |

PH02 不是 PASS、不是 N/A；other wave 回原 Owner。

## 4｜首批 per-op admission

已准入（詳 `FIRST_BATCH_ADMISSION.json`）：

1. `W1-API-01` — 四 API，entry `B0/impl/b0_g3_bridge.py`。
2. `W1-R3-01` — pack identity，entry `B0/impl/b0_g3_consumer.py`。
3. `W1-HOST-01` — fresh consume，entry `B0/check/b0_served_consumer.py`。
4. functional SoD — 分離 process＋獨立 assertion，entry `b0_checker`／`b0_consumer`。
5. `W2-DELTA-01` — READ only，entry `B0/impl/b0_case_consumer.py w2-read`。

`W1-R3-02`／`W1-R3-04` 已以 `B1/check/b1_probes.py` 實作並 probe PASS；依 `PENDING_ADMISSION.json` 列 **implemented-pending**，不計入首批 5。

首批 5 ops 中，API-01／R3-01／HOST-01 是 V_existing；B1 的 83 中已准入 SOD 與 W2 READ 兩項。
其餘 **81** atoms（63 ECP、2 cases、5 ACC、5 FUO、6 WP）仍在本合同，逐 op 另核 entry／preflight／expected；不得以文件採納代替真施工。

## 5｜Entry 修正

- 舊 `W1/check/run_cases_nf.py` 對 `@2` pack 回 `SCHEMA_UNSUPPORTED`，**不是** B1 cases／ECP 的有效 entry。
- B1 cases 改用 `B0/impl/b0_case_runner.py`；本輪真跑得 8 PASS／2 REALIZATION／4 NOT_RUN。
- Host 30 atoms（21 other-host cells＋9 child）已 PH02；候選原先漏 GPT_WORK 7，已由 `RVI_RECONCILIATION` 修正；`W1/impl/host_facade.py` 不再是本期 Host entry。
- W2 effect 10 atoms 回 W2；`W1/check/w2_receiver.py` 不在本期。

## 6｜不宣

W1 全波、PH01 MVP 完成、其他 Host PASS、W2 protected effect、S5、W3／W4、Release、external independent acceptance。
