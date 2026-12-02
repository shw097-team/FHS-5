# FHS-5_PLP_PH01_W1_B0｜CLOSEOUT（r3 targeted）

`FHS5-PLP/PH01/W1/B0` · run `b0-r3-20261201T0320Z` · 前輪 payload `654d76d2…`（77 members）保持不變

---

## 1｜本輪做了什麼

保留 r2 已凍結的 C1–C5／Q8 實證，**不重跑**；只做四件當期必要差額：

1. **發布解阻**：`codex/w1-b0-r2-20261201` 已推上 `https://github.com/shw097-team/FHS-5`，remote commit `5a4f60252d784650e792957cda8800b3c5859706`、tree 與本地相同；交付成員 87 檔、B0 11 檔、OpenSpec 4 檔真讀回（見 `PUBLICATION_READBACK_AFTER_PUSH.json`）。
2. **C6 定向解阻**：以 `host_facade` 驅動**真七階段**（Selected→Loaded→Installed(REASONED_NA)→Bound→Invoked→ActualServed→Consumed），每階有型別證據；ActualServed 的 served bytes 由 fresh process 重新 parse/use/readback，`served_sha256=fb166dd2…`。
3. **C7 定向解阻**：cold-off 探針（含 positive control）、env flag 拒、effect gate OFF→`NOT_ADMITTED`、ON（TEST fixture）→scratch-only `APPLIED_TEST_ONLY`、product scope→`SCOPE_MISMATCH`、canonical target→`PATH_OUTSIDE_ROOT`；digest observer 先偵測到刻意變更再還原，證明 `forbidden_effect_count=0` 的觀測器可證偽。
4. **對帳與回源**：Case 13＝9 copied＋4 reference-only，9＝7 executed＋2 realization；另 1 列 W2 material；67 ECP 逐列回源，**0 列有 observed 欄位、0 列缺 source**。

---

## 2｜真值

| 項目 | r2 | r3 | 說明 |
|---|---|---|---|
| C1–C5／Q8 | PASS（self-check） | **REUSE_VERIFIED** | 同 bytes／同入口／同 scope；未重跑 |
| C6 Host | PARTIAL（僅觀測） | **PASS_LOCAL_ALL_SEVEN** | 七階全 observed；21＋9 全域分母未縮 |
| C7 OFF/ON＋observer | NOT_COVERED | **PASS_LOCAL** | cold-off＋正控＋gate＋observer 正控 |
| C7 SoD | AUTHOR_SELF_CHECK | **仍 AUTHOR_SELF_CHECK** | 無 distinct Checker／Consumer principal |
| Case 對帳 | 8＋2＋4 未解釋 | **已解釋 14 列** | 13 W1＝9＋4；9＝7＋2；＋1 W2 |
| 67 ECP | 結構 38＋29 | **逐列回源** | 0 observed；0 missing |
| forbidden effect | 0 | **0（觀測器已正控）** | canonical digest 全同 |
| 獨立接受 | NOT_CLAIMED | **NOT_CLAIMED** | B0-U05 未解 |

**總判定：`PARTIAL_QUALIFIED`（較 r2 增強）。**

- 技術切片 C1–C7（local）與 Q8 皆有真 raw。
- 仍未達 `SCOPED_B0_QUALIFIED` 的完整條件：缺 distinct principal、其他 Host、21＋9 全格、OPS install/bind。
- 未宣 W1 全波／PH01 MVP／Checkpoint A／W2 effect／Release。

---

## 3｜C6 七階段證據（`c6/host_stages.json`）

| stage | 證據 |
|---|---|
| Selected | host_id `CODEX_NATIVE_LOCAL:DESKTOP-57EO414`、python/platform 版本 |
| Loaded | 實際 import 的 3 個 module slot＋loaded_sha256 |
| Installed | `REASONED_NA_NATIVE_ENTRY`（native 無 installer） |
| Bound | `binding.json`：entry path＋entry_sha256＋scope＋pack pin |
| Invoked | 真 subprocess `b0_g3_bridge.py inspect`：argv／exit／stdout_sha／stderr_sha |
| ActualServed | `served/context.md`（rendered context）＋served_sha256＋scope_echo＋served_at |
| Consumed | fresh process `fresh-served-10548-child`：served_sha 相同、readback 重驗 |

NEG：skill bytes as Loaded→`HOST_PENDING`；exit0 as served→`SERVED_UNVERIFIED`；stage out-of-order→`HOST_ABI_DRIFT`；hash-only as consumed→`CONSUMER_UNVERIFIED`；cross-host→`HOST_ABI_DRIFT`。

其他 Host（ChatGPT／GPT_WORK／Hermes）＝`NOT_OBSERVED`；21 格＋9 child 分母保留。

---

## 4｜C7 OFF/ON＋observer（`c7/off_on.json`、`c7/observer.json`）

- cold-off：`b0_forbidden_alpha/beta` 在冷啟動子程序不可 import；positive control `json` 可 import → 探針可看到成功。
- env flag：`FHS5_B0_EFFECT_ON` 單獨存在→`ENV_FLAG_NOT_EVIDENCE`。
- gate：OFF→`NOT_ADMITTED`；ON(TEST fixture, scope `B0-TEST`)→scratch 寫入＋readback；product scope `W1-NF-01`→`SCOPE_MISMATCH`；canonical target→`PATH_OUTSIDE_ROOT`；`product_effect=NOT_ADMITTED`、`real_grant_present=false`。
- observer：scratch 變更→digest 改變（detected）；還原→digest 相同；Z1／Z2／B0-MP canonical 全部不變。

---

## 5｜Case 與 ECP 對帳

### Case（`case_reconciliation.json`）

```text
Z1/W1 original 13 = 9 copied + 4 reference-only
9 copied         = 7 actual-executed + 2 realization (API-01→BUILD-02, R3-01→BUILD-03)
run rows 14      = 9 W1 copied + 1 W2 material (W2-AUTH-01) + 4 W1 reference-only
verdicts         = PASS 8 / REALIZATION_PASS 2 / NOT_RUN 4 / FAIL 0
```

4 個 NOT_RUN：`W1-HOST-01`、`W1-HERMES-01`、`W1-R3-02`、`W1-R3-04`（原 asset 未複製，ID／SHA 保留）。
原 Oracle `executable=false`（API-01／R3-01／未複製 POS）保持原 bytes；7 個 copied NEG／SEC 原 Oracle 本來就是 `executable=true`，未被改寫。

### 67 ECP（`ecp_ledger.json`）

| 指標 | 值 |
|---|---|
| 總列 | 67（DEV 38＋OPS 29） |
| 有 `observed` 欄位 | **0** |
| 在 Z1 源檔逐字找到 | 67/67（DEV L126–163；OPS L108–136） |
| 缺 source | 0 |
| author_status | CLOSED_AUTHOR_LOCAL 38／CLOSED_WITH_NAMED_HOLD 2／ORIGINAL_DOMAIN_HOLD 27 |
| original_domain | NOT_APPLICABLE 40／REQUIRED 27 |

**結構存在 ≠ 產品執行**；本輪不把任何 ECP 列升為 PASS。

---

## 6｜Payload／B1

| 物件 | 值 |
|---|---|
| r3 payload | `176f6b021153e23715b2dfa02b38dc20133718c575529ab56d3901c81f9648b7`，35 members |
| r2 payload（保留） | `654d76d2c5a898f8cd6bb97631164f8e3521bb77f39edb24c580216b4ffc38da`，77 members |
| B1 readback（r3） | 35/35；`readback_ok=true` |
| B1 remaining | 9 項（見 HANDOFF §4），本輪更新 HOST／CASES／ECP／SOD 的證據欄 |

---

## 7｜未證／缺口

| ID | 缺口 | 影響 | Owner |
|---|---|---|---|
| B0-U05 | distinct Checker／Consumer principal | independent acceptance | Human Owner |
| C6-GLOBAL | 其他 Host、21＋9 全格、install/bind | W1 全波 Host | Host Owner |
| C7-OPS | 真 OPS install／service OFF/ON | protected OPS | OPS＋Host grant |
| B0-U04 | W2-05/06 ISSUED | W2 effect | Original Issuer |
| POS-ORACLE | API-01／R3-01 原 `executable=false` | 只算 realization | Case Owner 另版凍結 |

---

## 8｜發布

- r2 分支已推：`5a4f60252d784650e792957cda8800b3c5859706`。
- r3 交付 commit 與 remote tree 讀回見 `PUBLICATION_READBACK_AFTER_PUSH.json`。
- 未強推、未改 main／Current、未切 S5、未合併 PR。
