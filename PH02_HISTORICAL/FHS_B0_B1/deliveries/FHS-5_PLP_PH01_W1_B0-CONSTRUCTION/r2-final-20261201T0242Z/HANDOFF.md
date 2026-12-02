# FHS-5_PLP_PH01_W1_B0｜HANDOFF

`FHS5-PLP/PH01/W1/B0` · run `b0-r2-20261201T0242Z` · `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION`

本 HANDOFF 只交接**已真跑**的 B0 切片與 **B1 最小剩餘**；不宣 W1 全波、不代簽 Owner acceptance、不授任何 effect。

---

## 1｜接手第一步（只讀這些）

1. `B0_PAYLOAD/PAYLOAD_MANIFEST.json`：77 members；manifest SHA-256 `654d76d2c5a898f8cd6bb97631164f8e3521bb77f39edb24c580216b4ffc38da`。
2. `B1_READBACK.json`：fresh process 逐檔驗證 77/77；`readback_ok=true`。
3. `B0_PAYLOAD/PINS.json`：四前 pins（B0-MP、Z1、Z2、repo）。
4. `B0_PAYLOAD/run/results.json`：Q1–Q8 verdict；`forbidden_effect_count=0`。
5. 需要原 clause 時，按 `00_ORSP_INDEX.md` 的 exact span 回 `S`／`R`／Z1／Z2；不要重讀全 W1M。

驗證指令（唯讀）：

```powershell
cd C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\b0-r2-20261201
python -B B0\check\b0_b1_readback.py read `
  --payload-root "C:\Projects\Agent_Workspace\FHS-5_Workspace\deliveries\FHS-5_PLP_PH01_W1_B0-CONSTRUCTION\r2-final-20261201T0242Z\B0_PAYLOAD"
```

期望：`readback_ok=true`、`verified_count==member_count==77`、9 項 remaining。

---

## 2｜Roots／entry

| 根 | 路徑 |
|---|---|
| S（上游唯讀） | `C:\Users\user\Downloads\FHS-5` |
| R（唯一實作／證據根） | `C:\Projects\Agent_Workspace\FHS-5_Workspace` |
| B0 施工 worktree | `R\worktrees\b0-r2-20261201`（branch `codex/w1-b0-r2-20261201`，base `f9a2a87…`） |
| B0-MP 合同 | `R\deliveries\FHS-5_PLP_PH01_W1_B0-MP\r2-adopted-20261130\FHS-5_PLP_PH01_W1_B0-MP` |
| Z1 | `R\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY\FHS-5_PLP_W1_NATIVE_FIRST` |
| Z2 | 同層 `...\FHS-5_PLP_W2_NATIVE_FIRST` |
| W（W0 歷史） | `R\worktrees\g3-20261127`（未改） |
| 本次 run | `R\B0_WORK\r2-20261201T0242Z` |
| 本次交付 | `R\deliveries\FHS-5_PLP_PH01_W1_B0-CONSTRUCTION\r2-final-20261201T0242Z` |

| 入口 | 用途 |
|---|---|
| `B0/check/b0_harness.py` | Q1–Q8 全跑（寫新 run root） |
| `B0/check/b0_b1_readback.py freeze|read` | payload 凍結／fresh B1 讀回 |
| `B0/impl/b0_g3_consumer.py` | C1／C8：Z1 @2 case receipt、W0 handoff／P8／checklist |
| `B0/impl/b0_g3_bridge.py` | C3／C4：四 API、clause／path／JSON probe |
| `B0/impl/b0_b0mp_projection.py` | C5：04→generic projection、舊新 parity |
| `B0/impl/b0_case_consumer.py` | C2／C8：02 baseline checklist、W2 typed READ |
| `B0/impl/b0_guide_verifier.py` | C4：兩期九鍵 verified pair、兩模式 |
| `B0/impl/b0_trace_projection.py` | C2：雙向 TraceGraph |
| `B0/impl/b0_case_runner.py` | Q1–Q7：13 案 predicate＋正控＋pre/post |

重跑（新 run id，不覆蓋歷史）：

```powershell
$run="C:\Projects\Agent_Workspace\FHS-5_Workspace\B0_WORK\r3-<new_id>"
python -B B0\check\b0_harness.py `
  --run-root $run `
  --b0-root "C:\Projects\Agent_Workspace\FHS-5_Workspace\deliveries\FHS-5_PLP_PH01_W1_B0-MP\r2-adopted-20261130\FHS-5_PLP_PH01_W1_B0-MP" `
  --b0-sha d4b62b16bc2dded2dadaf2028376c90727e00a479d2ce545beb2d23f2d418fdd `
  --z1 "...\FHS-5_PLP_W1_NATIVE_FIRST" --z2 "...\FHS-5_PLP_W2_NATIVE_FIRST" `
  --s-root "C:\Users\user\Downloads\FHS-5" `
  --r-root "C:\Projects\Agent_Workspace\FHS-5_Workspace" `
  --w-root "C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\g3-20261127" `
  --work-id "<new_id>"
```

---

## 3｜已完成（可直接 reuse，勿重做）

| 資產 | 狀態 | 邊界 |
|---|---|---|
| B0-BUILD-01..07 七支工具 | 已實作、已跑 POS／NEG | 只作 adapter；不改原 reader 門檻 |
| Q1 C1 | PASS（self-check） | 863 checks／44 items／4 NEG |
| Q2 C2 | PASS（self-check） | 0 findings／0 wrote；TraceGraph 116/408 |
| Q3 C3 | PASS（self-check） | full body／span／三 identity；7 path NEG |
| Q4 C4 | PASS（self-check） | 九鍵兩期；PARK 候選；非 grant |
| Q5 C5 | PASS（self-check） | 9 案 parity 0 fail；rollback `ok` |
| Q8 C8 | PASS（self-check） | fresh consumer；W2 READ |
| Case runner | 8 PASS／2 realization／4 NOT_RUN | 原 `executable=false` 未改 |
| payload＋B1 readback | 77/77 verified | 只供 B1 planning |

---

## 4｜B1 最小剩餘（`B1_minimum=(R−V_existing−V_B0)∪I`）

本輪 `I=[]`（無新 source／Oracle／host 變更）。以下 9 項已去重，**不是**預造數量；每項都需具權 Owner 與真 entry。

| # | ID | 剩餘 predicate | Owner／authority | Entry | Oracle |
|---|---|---|---|---|---|
| 1 | B1-W1-ECP | 67 ECP 逐義產品 qualification（B0 只證 38＋29 結構） | W1 Case Owner／W1 全波 grant | `W1/check/run_cases_nf.py` | Z1 05 `f00b…` work_orders |
| 2 | B1-W1-CASES | 13/13 原 Case acceptance（4 案未複製；2 案 POS 仍 `executable=false`） | W1 Case Owner／Oracle realization freeze | `B0/impl/b0_case_runner.py` | Z1 `assets/oracles` |
| 3 | B1-W1-HOST | 21 Host 格＋9 child；Installed／Bound／ActualServed 真 raw | Host Owner／Host entry＋served raw | `W1/impl/host_facade.py` | `W1-HOST-01..03` |
| 4 | B1-W1-SOD | distinct Checker／Consumer principal | Human Owner／B0-U05 | `B0/check/b0_harness.py` | `02_OVQP §2.4` |
| 5 | B1-W1-PROJ | 3+2 shadow → canonical（S5） | PLP Owner／另案 S5 adoption | `B0/impl/b0_b0mp_projection.py` | Z1 05 `digest_contract` |
| 6 | B1-W2-READ | W2 minimal READ/DRAFT 收斂（selector 已通，未 closure） | W2 Owner | `B0/impl/b0_case_consumer.py w2-read` | Z2 05 `7bdc…` |
| 7 | B1-W2-EFFECT | W2 protected effect（12 案 NOT_ADMITTED） | Original Issuer／B0-U04 | `W1/check/w2_receiver.py` | `W2-AUTH-01` |
| 8 | B1-W0-HOLDS | W0 H01／H02／H03／H08 closure（`W0_INPUT_PARTIAL`） | W0 Case Owner | `G3_20261127` w0_close | W0 P8 `1b4bbcc9…` |
| 9 | B1-W34 | W3 Challenge／FAR＋W4 Independent／Release | PLP Release Owner | N/A | N/A |

建議起手順序：**#4 SoD → #3 Host → #1 ECP → #2 Cases → #6 W2 READ → #7 W2 EFFECT → #8 W0 → #5 S5 → #9 W34**。
理由：#4／#3 決定 acceptance 與 served 真值；#1／#2 才可把 W1 由 `SCOPED` 推向全波；#7 需 ISSUED grant，不能提前。

---

## 5｜LastGood／rollback

| 物件 | LastGood | 回取 |
|---|---|---|
| Z1 原六檔＋26 assets | `f00b4ee9…` | `g3pack.verify_pack(Z1, "f00b…")` → `ok=true` |
| Z2 原六檔＋25 assets | `7bdc4a0a…` | 同上 |
| B0-MP 04 | `d4b62b16…` | `04_SOURCE_MANIFEST.json` 未變（Q5 rollback readback） |
| B0 施工 code | commit `codex/w1-b0-r2-20261201` | 見 `PUBLICATION_READBACK.json` commit |
| run 證據 | 本 payload `654d76d2…` | 逐檔 digest；缺檔即 `HANDOFF_INCOMPLETE` |

DEV 回滾用 preimage／reverse patch；OPS 用 host-specific compensate／uninstall。`git revert`／`reset --hard`／`clean -fd` **不代** OPS recovery。

---

## 6｜停止條件（只停受影）

- source pin／scope／manifest 不符 → 停該 operation。
- `SCHEMA_UNSUPPORTED` → 停該 C3／C4／C5／C8，先補對應 adapter；不降 guard。
- path／secret／ACL／SoD 未證 → 停該 effect。
- Host 未觀測 → 停該 Host claim。
- W2 無 ISSUED → 只 READ／DRAFT。
- 同根因 2 次無新資料 → PARK／`STOP_SCOPED`，交 Owner。

---

## 7｜Do not

- 不要把本 B0 結果宣成 W1 全波／PH01 MVP／Checkpoint A／Release。
- 不要以 `permit=true`、ECP、Advice、manifest、B0 文件採納當產品 grant。
- 不要改原 Oracle／fixture／05／04，或把 `executable=false` 改成 true。
- 不要直接以 B0-MP 04 餵 `nf_reader`／`bridge_nf`；走 `B0/impl/b0_b0mp_projection.py`。
- 不要用同一 principal 冒 independent Checker／Consumer。
- 不要把 fixture 數值當兩期 Guide 事實。

---

## 8｜真值摘要（給下一位）

```text
B0_RESULT                 = PARTIAL_QUALIFIED
C1..C5 / Q8               = PASS (AUTHOR_SELF_CHECK)
C6                        = PARTIAL_CODEX_SLICE_ONLY
C7                        = PARTIAL_UNBOUND_SOD_AND_HOST
CASES                     = 8 PASS / 2 REALIZATION_PASS / 4 NOT_RUN / 0 FAIL
FORBIDDEN_EFFECTS         = 0
INDEPENDENT_ACCEPTANCE    = NOT_CLAIMED
B1_ADMISSION              = PAYLOAD_READBACK_OK (77/77), CONSTRUCTION_NOT_STARTED
W1_FULL_WAVE / MVP / CP-A = NOT_CLAIMED
W2_EFFECT / RELEASE       = NOT_ADMITTED
```
