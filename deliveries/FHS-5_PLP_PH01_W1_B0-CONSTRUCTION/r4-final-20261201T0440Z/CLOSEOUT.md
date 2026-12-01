# FHS-5_PLP_PH01_W1_B0｜CLOSEOUT（r4 final）

`FHS5-PLP/PH01/W1/B0` · run `b0-r4-20261201T0440Z` · 前輪 r2／r3 payload 保留不變

---

## 1｜本輪四項真差額

### T1 B1 Reader 與真剩餘集合（已重寫）

`B0/check/b0_b1_readback.py` v2：

- 驗 manifest schema／member_count／唯一路徑／每 member bytes＋sha／member_set；**parse 與 hash 用同一 verified bytes**。
- 只接受已知 schema（`RunSummary@1`、`TargetedSummary@1/@2`）；未知 schema、錯 scope／namespace、缺 member 一律拒絕。
- 真正計算 `B1_minimum=(R_required−V_existing−V_B0)∪I`：
  - `R_required`：130 atoms（67 ECP＋13 cases＋21 host cells＋9 child＋SOD＋S5＋12 W2＋4 W0 HOLD＋2 W34）。
  - applicable：**90**；`REASONED_NA`：40（original_domain=NOT_APPLICABLE 的 ECP）。
  - `V_existing`：0（沒有 raw pin 的不升格）。
  - `V_B0`：**15**（7 個 original-case PASS、CODEX 7 階、W2-AUTH-01 READ）。
  - `I`：0。
  - **remaining：75**，逐 atom 有 owner／authority／entry／oracle／dedup_key。
- 五個反證全部通過：加入有效 predicate → 少 1；抽掉證據 → 回來 1；空證據 → 回到 90；錯 scope／namespace → 拒絕。
- 額外 tamper：改 `results.json` 單 byte → `CONSUMER_UNVERIFIED`（`B1_TAMPER_TEST.json`）。
- 九組（B1-W1-ECP 27／CASES 6／HOST 23／SOD 1／PROJ 1／W2-EFFECT 10／W2-READ 1／W0 4／W34 2）只作索引，不是集合本身。

### T2 C6／C7／C8 真產品語義

- **C6 七階綁定同一 named operation**：WorkOrder `W1-D2`／case `W1-API-01`／clause `00_W1_PI_PD.md#6.3 Bridge 四 API 與 BodyResolver`。
  - Bound：binding 內含七鍵 WO、case、clause、clause_text_sha。
  - Invoked：真跑 `b0_g3_bridge.py clause`（同名 heading），exit 0。
  - ActualServed：served bytes 內含 named block＋**完整 clause 正文**（1,779 B）。
  - Consumed：fresh process 解析 work_order／case／clause／clause_text_sha 並**重算 clause 正文 sha**，完全相符。
  - NEG：failed invoke→`BODY_RESOLVER_UNBOUND`；stale served→`SERVED_STALE`；錯 clause digest→`CONSUMER_UNVERIFIED`；skill as Loaded→`HOST_PENDING`；out-of-order→`HOST_ABI_DRIFT`；cross-host→`HOST_ABI_DRIFT`。
- **C7 兩條產品路徑**：同一 bounded task（解析 `01_W1_DEV_ECP.md#D1 Bootstrap 與 LastGood`）：
  - Native direct（body_resolver）與 Guide/Bridge（`b0_g3_bridge`）之 clause_id／path／line span／text sha／NEG 數全等（`e2859c47…`）。
  - fresh consumer 實際使用同一 clause 正文。
  - cold-off／env flag／OFF-ON gate 只列 **controls**，不冒充產品 POS；`product_effect=NOT_ADMITTED`。
- **安全**：observer 正控（刻意改檔→偵測、還原→相同）；canonical Z1／Z2／B0-MP 不變；不以「最終 digest 不變」外推全域零禁止效果，OPS 範圍如實 `NOT_COVERED`。

### T3 Active 證據核銷與 reuse 修正

- r2 reuse **不再直接宣稱**：先驗 manifest（654d76d2…）、62 項 member digest、`run/results.json`（febcb596…）、schema、pins subject/scope。
- 證據稽核發現 Q4 `PACKAGE_FIRST` 的 rendered context digest 未持久化；本輪以同一 pin／host／scope **重現 derived bytes**，sha `f5867e04…` 與原記錄**完全相同**（`q4_reproduction.json`），因此 reuse 判為 `REUSE_VERIFIED`，並保留 finding。
- **HOST-01** 補 realization：Z1 原始 fixture／oracle（executable=false 原樣）＋本地七階 consumed raw；三項 required observation 全成立（`host01_realization.json`）。
- **W0 HARD dependency**：H01/H02/H03/H08 全 `NOT_HARD`（`w0_dependency.json`）；C1 五個 NEG 本輪補齊（含 `HANDOFF_INCOMPLETE`）。
- Case 對帳修正：13＝9 copied＋4 reference-only；9＝7 executed＋2 realization；4 reference-only＝**1 realization（HOST-01）＋3 not run**；＋1 W2 material；14 列＝8 PASS＋3 REALIZATION＋3 NOT_RUN。

### T4 資格分帳

| 裁決 | 值 | 理由 |
|---|---|---|
| B0 技術資格 | **PARTIAL_SCOPED** | C1–C8 可執行 predicate 全真跑；仍缺 distinct principal／其他 Host |
| 獨立接受 | **NOT_ADMITTED** | B0-U05；無 distinct Checker／Consumer principal |
| B1 admission | **PLAN_ADMITTED_CONSTRUCTION_CONDITIONAL** | 真剩餘集合 75 atoms＋fresh readback OK；施工前件仍含 SoD／權責 |
| W1 全波／MVP／CP-A／W2 effect／Release | **NOT_CLAIMED** | 不變 |

---

## 2｜payload 與讀回

| 物件 | 值 |
|---|---|
| r4 payload | `ea9294a6e31fc112f8577f17648fabecb2a50c02906afa50f6f36369123ce3dd`，62 members |
| B1 readback | `readback_ok=true`；V_B0=15、remaining=75、五反證全過 |
| tamper | 單 byte 改動→`CONSUMER_UNVERIFIED` |
| r2／r3 payload | `654d76d2…`（77）／`176f6b02…`（35）保留 |

---

## 3｜剩餘阻斷（真 remaining，不是九組口號）

75 atoms；主要分佈：

- 27 個 `original_domain=REQUIRED` 的 ECP 逐義產品 qualification。
- 6 個 W1 case acceptance（4 未複製＋API-01／R3-01 realization 待 Case Owner 裁）。
- 23 個其他 Host cell／9 child。
- 1 個 distinct principal（SoD）。
- 1 個 S5 switch。
- 10 個 W2 effect＋1 個 W2 READ closure。
- 4 個 W0 HOLD。
- 2 個 W3／W4。

完整 atom 清單見 `B1_READBACK.json.remaining_atoms`。

---

## 4｜發布

- 前輪 head（已驗）：`22e11872…`。
- 本輪 commit／tree／remote readback 見 `PUBLICATION_READBACK_AFTER_PUSH.json`。
- 未強推、未改 main／Current、未切 ABI、未合併 PR。
