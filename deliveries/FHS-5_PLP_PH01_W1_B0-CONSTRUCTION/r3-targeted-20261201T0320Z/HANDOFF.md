# FHS-5_PLP_PH01_W1_B0｜HANDOFF（r3 targeted）

`b0-r3-20261201T0320Z` · 前輪 `r2-final-20261201T0242Z` 保留

---

## 1｜接手第一步

1. 讀 `B0_PAYLOAD/PAYLOAD_MANIFEST.json`（35 members，`176f6b02…`）與 `B1_READBACK.json`（35/35）。
2. 讀 `B0_PAYLOAD/run/results.json`：`verdict=PASS_LOCAL`、C6 七階、C7 gate／observer、case／ECP 對帳、B1 9 項。
3. 讀 `PUBLICATION_READBACK_AFTER_PUSH.json` 取得 remote commit／tree。
4. 需要前輪完整 Q1–Q8 raw 時回 `R\deliveries\...\r2-final-20261201T0242Z`（payload 77 members）；r3 `reuse_record.json` 已記錄其 results SHA。

驗證：

```powershell
cd C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\b0-r2-20261201
python -B B0\check\b0_b1_readback.py read `
  --payload-root "C:\Projects\Agent_Workspace\FHS-5_Workspace\deliveries\FHS-5_PLP_PH01_W1_B0-CONSTRUCTION\r3-targeted-20261201T0320Z\B0_PAYLOAD"
```

---

## 2｜入口

| 入口 | 用途 |
|---|---|
| `B0/check/b0_harness.py` | Q1–Q8（r2 已跑，勿無故重跑） |
| `B0/check/b0_targeted.py` | 本輪 orchestrator：reuse＋C6/C7＋對帳 |
| `B0/check/b0_host_stages.py` | 七階真 ledger＋5 NEG |
| `B0/check/b0_served_consumer.py` | fresh consume served bytes |
| `B0/check/b0_off_on.py` | cold-off＋正控＋gate OFF/ON |
| `B0/check/b0_observer.py` | observer 正控（偵測刻意變更） |
| `B0/check/b0_b1_readback.py` | payload freeze／fresh B1 read |
| `B0/impl/*` | 七支 BUILD adapter（同 r2） |

---

## 3｜已完成（勿重做）

- C1–C5／Q8：r2 真跑、r3 以 `reuse_record.json` 驗證同 bytes（未重跑）。
- C6 local：七階＋5 NEG。
- C7 local：OFF/ON＋env flag＋observer 正控。
- Case：13＝9＋4；9＝7＋2；14 列分解。
- ECP：67 列回源、0 observed。
- 發布：r2 head `5a4f602` 已 remote 驗證。

---

## 4｜B1 最小剩餘（9 項，已更新證據）

| # | ID | 剩餘 | 本輪新證據 | Owner／entry |
|---|---|---|---|---|
| 1 | B1-W1-ECP | 67 ECP 逐義產品 qualification | 67 列結構回源、0 observed | W1 Case Owner／`run_cases_nf.py` |
| 2 | B1-W1-CASES | 13/13 原 Case 接受 | 13＝9＋4、9＝7＋2 已對帳 | Case Owner／`b0_case_runner.py` |
| 3 | B1-W1-HOST | 21 格＋9 child | local 七階已真跑；其他 Host 未觀測 | Host Owner／`host_facade.py` |
| 4 | B1-W1-SOD | distinct principal | 仍 self-check | Human Owner |
| 5 | B1-W1-PROJ | 3+2→canonical S5 | shadow parity 已證 | PLP Owner |
| 6 | B1-W2-READ | W2 READ/DRAFT closure | selector＋typed missing 已真讀 | W2 Owner |
| 7 | B1-W2-EFFECT | protected effect | 仍 NOT_ADMITTED | Issuer／B0-U04 |
| 8 | B1-W0-HOLDS | H01/02/03/08 | 未重開 W0 | W0 Case Owner |
| 9 | B1-W34 | W3/W4 | 未動 | Release Owner |

---

## 5｜停止條件

- 缺 distinct principal → 停「independent acceptance」升格，其餘可續。
- 其他 Host 無 served raw → 停該 Host 格。
- W2 無 ISSUED → 只 READ／DRAFT。
- 任何 path／secret／ACL 未證 → 停該 effect。
- 同根因 2 次無新資料 → PARK／STOP_SCOPED。

---

## 6｜Do not

- 不要用 local 七階宣 21＋9 全綠。
- 不要把 TEST fixture 的 ON 當產品 grant。
- 不要把 ECP 結構列當 observed PASS。
- 不要改原 Oracle／`executable=false`／Z1／Z2／B0-MP。
- 不要以同一 principal 冒 independent。

---

## 7｜真值摘要

```text
C1..C5 / Q8        = REUSE_VERIFIED (r2 PASS, author self-check)
C6                 = PASS_LOCAL_ALL_SEVEN (21+9 global open)
C7 OFF/ON/observer = PASS_LOCAL
C7 SoD             = AUTHOR_SELF_CHECK
CASES              = 13 = 9+4 ; 9 = 7 executed + 2 realization ; +1 W2 row
ECP                = 67/67 sourced, 0 observed
FORBIDDEN          = 0 (observer positive control passed)
INDEPENDENT        = NOT_CLAIMED
B1                 = 9 named items, payload 35/35 readback OK
```
