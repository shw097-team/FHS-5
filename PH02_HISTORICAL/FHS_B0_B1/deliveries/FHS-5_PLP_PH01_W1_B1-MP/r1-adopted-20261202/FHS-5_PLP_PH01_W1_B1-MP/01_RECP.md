# 01｜RECP — B1 施工合同（r1）

`FHS5-PLP/PH01/W1/B1` · `r1-adopted-20261202` · authority `OWNER-AUTH-20261202-01`

## 1｜共同邊界

- 只寫 `R\B1_WORK\<run_id>`；canonical／B0 payload／Oracle／fixture 唯讀。
- 每 operation：同入口、同 candidate、同 Oracle、同 scope；NEG 單變量；PC10 同根因 ≤2。
- 只做 r1 的 83 atoms；PH02 35、other-wave 17 不在本期。
- W2 effect／S5／W3／W4／Release 未授，不得執行。

## 2｜逐組配方（修正 entry）

| group | 本期 atoms | owner | 真 entry | 狀態 |
|---|---:|---|---|---|
| B1-W1-ECP | 63 | W1 Case Owner | **PENDING_PER_ATOM** | 舊 `run_cases_nf.py` 對 @2 回 `SCHEMA_UNSUPPORTED`，不得再引用 |
| B1-W1-CASES | 2 | W1 Case Owner | `B1/check/b1_probes.py` | R3-02／R3-04 probe PASS；`IMPLEMENTED_NOT_ADMITTED` |
| B1-W1-SOD | 1 | Human Owner | `b0_checker`＋`b0_consumer` | functional process separation |
| B1-W2-READ | 1 | W2 Owner | `B0/impl/b0_case_consumer.py w2-read` | READ only |
| B1-W1-ACC | 5 | W1 Case Owner | acceptance review | A03 已 PH02 |
| B1-W1-FUO | 5 | W1 Case Owner | acceptance review | P06 已 PH02 |
| B1-W1-WP | 6 | W1 Case Owner | acceptance review | 6 WP |

63 ECP 沒有一個已證的通用 per-item runner；不得把 `run_cases_nf.py` 當 callable。
逐 atom 必須在執行前綁定既有 runner 或最小 adapter，並記 entry／argv／expected／raw。

## 3｜首批 per-op admission（5 項）

| op | entry | expected | authority | preflight | write set | recovery |
|---|---|---|---|---|---|---|
| W1-API-01 | `B0/impl/b0_g3_bridge.py` 四 API | clause 321–335／text `a91a…`／三 identity／zero write | W1 read | exact Z1 pin `f00b4…` | `R\B1_WORK\<run>` | 重讀原 pack；不改 canonical |
| W1-R3-01 | `B0/impl/b0_g3_consumer.py` inspect | 5／26／13／13 全 hash match | W1 read | Z1 05 pin | 同上 | 重算 assets |
| W1-HOST-01 | `B0/check/b0_served_consumer.py` | served `5a0c…`、consumed `a996…`、readback_at | W1 CODEX host | scope `W1-NF-01` | `R\B1_WORK\<run>` | 重讀 served；不跨 Host |
| functional SoD | `b0_checker`＋`b0_consumer` | process-separated checker 28/28；consumer used | Owner delegation | same candidate pin | `[]` | 重跑 checker |
| W2-DELTA-01 | `B0/impl/b0_case_consumer.py w2-read` | effect READ、typed missing、effect_applied=false | W2 READ/DRAFT | Z2 pin `7bdc…`、scope `W2-NF-01` | `R\B1_WORK\<run>` | 不重試 protected effect |

## 4｜NEXT（不在首批）

- `W1-R3-02`：skill bytes 不得升 Loaded；`b1_probes.py` 已 probe PASS，列 implemented-pending。
- `W1-R3-04`：workspace drift bounded；`b1_probes.py` 已 probe PASS，列 implemented-pending。
- 63 ECP：逐 atom 綁 entry／expected；不得批次假勾。
- ACC／FUO／WP 16：由 B1 acceptance review 逐項核，不由 runtime 自動 PASS。

## 5｜WriteSet／安全

- read：`[]`；run：`R\B1_WORK\<run>`；canonical：禁止。
- 憑證只在 Publisher 階段使用；不落 R／log／commit。
- 任何 protected effect、S5、Release 或 W2 grant 缺失，停該 op，不全域阻斷其他合法 op。

## 6｜停止

未具 entry／expected／authority 的 atom 不得宣 admitted；同根因 2 次無新材料 PARK；UNKNOWN 先 reconcile；超限 STOP_SCOPED。
