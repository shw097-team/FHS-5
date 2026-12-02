# 02｜OVQP — B1 驗收（r1）

`FHS5-PLP/PH01/W1/B1` · `r1-adopted-20261202`

## 1｜分母與公式

`B1_min=(R_required−V_existing−V_B0)∪I`

| 項 | 值 |
|---|---:|
| R total | 101 |
| applicable | 100 |
| reasoned N/A | 1（CODEX Installed） |
| V_B0 | 15 identities／14 applicable |
| V_existing | 3（API-01／R3-01／HOST-01） |
| I | 0 |
| **B1_min** | **83** |

歷史 131（148／146／2；114／17）只作 regression；補 7 個 GPT_WORK PH02 後完整候選 138（138=83+3+35+17），不得回寫 live 的 83。

## 2｜逐組驗收

| group | 必要 expected | 本輪狀態 |
|---|---|---|
| ECP 63 | 原 clause／span／expected／Oracle；同入口 POS＋單變量 NEG | 未全跑；逐 atom 綁 entry；不得假勾 |
| Cases 2 | R3-02 `HOST_PENDING`；R3-04 `WORKSPACE_DRIFT_BOUNDED` | probe PASS；`IMPLEMENTED_NOT_ADMITTED`，列 pending |
| SOD 1 | checker ≠ producer；process separation；no self-sign | 本輪 28/28＋consumer 成立 |
| W2 READ 1 | selected WO、typed missing、effect_applied=false、scope `W2-NF-01` | 本輪成立 |
| ACC 5 | A01／A02／A04／A05／A06 原義；A03 PH02 | 由 B0／B1 evidence 逐項核 |
| FUO 5 | P01–P05；P06 PH02 | 同上 |
| WP 6 | WM1-P01–P06 | 同上 |

## 3｜首批 evidence

| op | raw | verdict |
|---|---|---|
| W1-API-01 | `accepted-20261202T1000Z/CONSUMER_RECEIPT.json` | PASS |
| W1-R3-01 | 同上 `r3_01`＋`R3_ASSETS.json` | PASS |
| W1-HOST-01 | `HOST01_CONSUME.json`＋`CONSUMER_RECEIPT.host01` | PASS |
| functional SoD | `CHECKER_RECEIPT.json` 28/28 | PASS |
| W2-DELTA-01 | `W2_READ.json` | PASS（READ only） |

## 4｜真 entry 與拒收

- `run_cases_nf.py` 對 @2 = `SCHEMA_UNSUPPORTED`；不得作 B1 entry。
- 63 ECP 未綁 entry 前，`executable=false`；不得以文件或 count 代 PASS。
- R3-02／R3-04 已實作並 probe PASS，但未在 5-op admission 內；列 `PENDING_ADMISSION.json`。
- W2 effect／S5／W3／W4／Release 不在本期；不得以預設值准入。

## 5｜ACC 雙視角

沿用 `B0 acceptance-20261202/B1_ACC_CROSSWALK.json`：M1 `W1-ACC-01..12` 與 Z1 `W1-A01..06`＋`W1-CODEX-01..06` 是同一 12 項的兩視角，不合成 24 atoms；B1 的 6 ACC＋6 FUO 是候選切片。A03／P06 已 PH02。

## 6｜B1 接受條件

- 首批 5 op 的 entry／expected／raw／consumer 成立。
- 其餘 81 atoms 有具名 entry／owner／resume，不得宣完成。
- 不改 B0 payload、Oracle、fixture；不宣 W1 全波。
