# 00｜ORSP_INDEX — FHS-5_PLP_PH01_W1_B1-MP

`FHS5-PLP/PH01/W1/B1-MP` · `candidate-20261201` · `CANDIDATE_NOT_ADOPTED`

## 1｜身份與 ceiling

| 欄 | 值 |
|---|---|
| 上位 | GEN4 ADR → PH01 → W0-MP → W1M GEN4-r2 → B0-MP r2 |
| B0 基線 | r5 payload `c751e76c3cb236004ffcb3fa2b224f9a68212418ff63b221485852d71b21fbda`（63 members） |
| B0 資格 | `PARTIAL_SCOPED`；Independent `NOT_ADMITTED` |
| 本件 | B1 施工合同候選；非採納／非 Grant／非 W1 全波 |

## 2｜真集合

| 項 | 值 |
|---|---:|
| R_required | **146**（remaining 131＋V_B0 15） |
| applicable | 144（2 defer） |
| V_existing | 0（criteria 見 §5） |
| V_B0 | 15 |
| I | 0（surface 檢查見 §5） |
| **remaining** | **131** |
| ├ B1_NOW | **114** |
| └ B1_LATER | 17 |

## 3｜分組

| group | atoms | owner | authority | entry |
|---|---:|---|---|---|
| B1-W1-ECP | 65 | W1 Case Owner | W1 full-wave grant | W1/check/run_cases_nf.py |
| B1-W1-CASES | 6 | W1 Case Owner | Oracle realization / original acceptance | B0/impl/b0_case_runner.py |
| B1-W1-HOST | 23 | Host Owner | Host entry + served raw | W1/impl/host_facade.py |
| B1-W1-SOD | 1 | Human Owner | B0-U05 principal assignment | B0/check/b0_harness.py |
| B1-W1-PROJ | 1 | PLP Owner | separate S5 adoption | B0/impl/b0_b0mp_projection.py |
| B1-W2-EFFECT | 10 | Original Issuer | W2-05/W2-06 ISSUED grant | W1/check/w2_receiver.py |
| B1-W2-READ | 1 | W2 Owner | READ/DRAFT | B0/impl/b0_case_consumer.py w2-read |
| B1-W0-HOLDS | 4 | W0 Case Owner | W0 remediation | G3_20261127 w0_close |
| B1-W34 | 2 | PLP Release Owner | W3/W4 admission | N/A |
| B1-W1-ACC | 6 | W1 Case Owner | W1 full-wave grant | W1/check/run_cases_nf.py |
| B1-W1-FUO | 6 | W1 Case Owner | W1 full-wave grant | W1/check/run_cases_nf.py |
| B1-W1-WP | 6 | W1 Case Owner | W1 full-wave grant | W1/check/run_cases_nf.py |

## 4｜分母

| 分母 | 原量 | 本件 |
|---|---:|---|
| ECP | 67 | 65 applicable（2 defer） |
| Case | 13 | 6 remaining（3 realization 待裁＋3 NOT_RUN） |
| ACC／FUO／WP | 6／6／6 | 各 6 atoms |
| 118 矩陣 | 118 | 另帳 |
| Host | 21＋9 | CODEX 7 V_B0；23 remaining |
| W2 | 12 | 10 effect＋1 read closure |
| W0 HOLD | 4 | 原 ID |

## 5｜V／I 判準

- V_existing 只在「同 source pin＋同 Oracle＋同 operation＋fresh Consumer raw」時成立；本輪無新增，`V_CHECKS` 具名。
- I 依 ChangeCone 檢查 Z1 00/01/02/03/05、B0 04、oracle、host／policy；本次全部 `UNCHANGED_SINCE_R5`，故 I=[]。
- 40 N/A：38 裁 `NATIVE_REQUIRED`，2 defer（OPS-POST-04 Hermes、OPS-RB-01 container）。

## 6｜B0 出口

r5 Reader v3、freeze、tamper、reuse、C6/C7/C8 可直接 BIND；不再廣泛重啟 B0。
