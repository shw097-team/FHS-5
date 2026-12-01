# FHS-5_PLP_PH01_W1_B0｜HANDOFF（r4 final）

`b0-r4-20261201T0440Z` · payload `ea9294a6…`（62 members）

---

## 1｜接手第一步

```powershell
cd C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\b0-r2-20261201
python -B B0\check\b0_b1_readback.py read `
  --payload-root "C:\Projects\Agent_Workspace\FHS-5_Workspace\deliveries\FHS-5_PLP_PH01_W1_B0-CONSTRUCTION\r4-final-20261201T0440Z\B0_PAYLOAD"
```

期望：`readback_ok=true`、V_B0=15、remaining=75、五反證全 True。

讀 `B0_PAYLOAD/run/results.json`（TargetedSummary@2）與 `B1_READBACK.json`；需要 r2 完整 Q1–Q8 raw 時回 `r2-final-20261201T0242Z`。

---

## 2｜入口

| 入口 | 用途 |
|---|---|
| `B0/check/b0_b1_readback.py catalog|freeze|read` | 130 atom catalog、payload、真 B1 集合 |
| `B0/check/b0_targeted.py` | r4 orchestrator（reuse 驗證＋C6/C7/C8＋對帳） |
| `B0/check/b0_host_stages.py` | named-operation 七階＋6 NEG |
| `B0/check/b0_served_consumer.py` | 使用 clause 正文的 fresh consumer |
| `B0/check/b0_off_on.py` | 兩條產品路徑＋controls |
| `B0/check/b0_host01.py` | HOST-01 supplemental realization |
| `B0/check/b0_observer.py` | observer 正控 |
| `B0/impl/*` | BUILD-01..07 adapters |

---

## 3｜已成立（勿重做）

- C1–C5／Q8：r2 真跑；r4 reuse 以 manifest/member/results/schema/scope 驗證＋Q4 derived bytes 重現。
- C6：CODEX 七階綁 `W1-D2／W1-API-01／clause 6.3`。
- C7：Native direct vs Guide/Bridge 同 clause；controls 分開。
- HOST-01：supplemental realization。
- Case／ECP：13 分解與 67 回源。
- W0：H01/H02/H03/H08 皆 NOT_HARD。

---

## 4｜B1 剩餘（75 atoms，摘要）

| 組 | 數量 | 必要前件 |
|---|---:|---|
| B1-W1-ECP | 27 | W1 Case Owner＋全波 grant |
| B1-W1-CASES | 6 | Case Owner 裁 realization／未複製案 |
| B1-W1-HOST | 23 | Host Owner＋served raw（其他 Host／9 child） |
| B1-W1-SOD | 1 | Human Owner 指派 distinct principal |
| B1-W1-PROJ | 1 | PLP Owner S5 決策 |
| B1-W2-EFFECT | 10 | ISSUED grant（B0-U04） |
| B1-W2-READ | 1 | W2 READ closure |
| B1-W0-HOLDS | 4 | W0 Case Owner |
| B1-W34 | 2 | Release Owner |

（40 個 ECP 為 `REASONED_NA`，不進 B1；完整清單見 `remaining_atoms`。）

---

## 5｜停止條件

- 缺 distinct principal → 停 independent acceptance／B1 construction 的 SoD 前件。
- 其他 Host 無 served raw → 停該 14 cell＋9 child。
- W2 無 ISSUED → 只 READ／DRAFT。
- S5 未具權 → 不切 ABI。

---

## 6｜Do not

- 不要用 75 atoms 的「9 組索引」代替逐 atom 清單。
- 不要把 controls 當產品 POS。
- 不要把 realization 當原 Case PASS。
- 不要以同一 principal 冒 independent。
- 不要改 frozen Oracle／`executable=false`／Z1／Z2／B0-MP。

---

## 7｜真值

```text
B0_TECHNICAL      = PARTIAL_SCOPED
INDEPENDENT       = NOT_ADMITTED (B0-U05)
B1_ADMISSION      = PLAN_ADMITTED_CONSTRUCTION_CONDITIONAL
B1_REMAINING      = 75 atoms (R=130, applicable=90, V_B0=15, I=0)
FORBIDDEN         = 0 (observer positive control)
W1_FULL/MVP/CP-A  = NOT_CLAIMED
```
