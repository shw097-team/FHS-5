# 00｜ORSP_INDEX — FHS-5_PLP_PH01_W1_B1-MP

`FHS5-PLP/PH01/W1/B1-MP` · `candidate-20261201` · `CANDIDATE_NOT_ADOPTED` · 施工合同候選

## 1｜身份與 claim ceiling

| 欄 | 值 |
|---|---|
| 文件 | `FHS-5_PLP_PH01_W1_B1-MP` |
| revision | `candidate-20261201` |
| 上位 | GEN4 ADR → PH01 → W0-MP → W1M GEN4-r2 → B0-MP r2 |
| B0 基線 | r5 payload `c751e76c3cb236004ffcb3fa2b224f9a68212418ff63b221485852d71b21fbda`（63 members） |
| B0 資格 | `PARTIAL_SCOPED`；Independent `NOT_ADMITTED` |
| 本件 | B1 施工合同**候選**；不是採納、不是 Grant、不是 W1 全波 |

**Claim ceiling**：本件支撐「依 00/01/02/04 執行 B1 最小必要集合」的候選；不可支撐 W1 全波、PH01 MVP、Checkpoint A、W2 effect、S5 切換或 Release。

## 2｜真剩餘集合

`B1_minimum = (R_required − V_existing − V_B0) ∪ I`

| 項 | 值 |
|---|---:|
| R_required atoms | 130 |
| applicable | 128 |
| V_existing | 0 |
| V_B0 | 15 |
| I | 0 |
| **remaining** | **113** |

### 2.1 分組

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

### 2.2 V_B0（已接受，不重做）

`HOST:CODEX:ActualServed`, `HOST:CODEX:Bound`, `HOST:CODEX:Consumed`, `HOST:CODEX:Installed`, `HOST:CODEX:Invoked`, `HOST:CODEX:Loaded`, `HOST:CODEX:Selected`, `W1-CASE:W1-ABI-01`, `W1-CASE:W1-ABI-02`, `W1-CASE:W1-HOST-02`, `W1-CASE:W1-HOST-03`, `W1-CASE:W1-R3-03`, `W1-CASE:W1-R3-05`, `W1-CASE:W1-SEC-01`, `W2-READ:W2-AUTH-01`

### 2.3 40 個 original-domain N/A 的裁適

| 裁適 | 數量 | 說明 |
|---|---:|---|
| NATIVE_REQUIRED | 38 | 原標籤為 N/A，但屬 Native 必要控制（WriteSet／禁止項／postcondition／readback／receiver ABI 等） |
| DEFER | 2 | `OPS-POST-04`（Hermes 3 child）、`OPS-RB-01`（container probe） |

規則：原 N/A 不是 B1 排除的同義詞；逐 id 裁適，`adjudication` 欄可回查。

## 3｜D1–D3

| 層 | 必要 |
|---|---|
| D1 原義 | namespace／source raw SHA／original id／child／kind／scope／profile／host／原文 span |
| D2 操作 | 原 WO 七鍵／entry／version／fixture／run／effect／WriteSet |
| D3 證據 | frozen expected／Oracle／CaseSet／actual field／raw SHA／observer／Checker／Consumer／claim ceiling |

所有 remaining atom 皆附 `source`／`source_pin`；pin 變更即由 ChangeCone 進入 `I`，不得以舊 evidence 核銷。

## 4｜分母（保留）

| 分母 | 原量 | 本件 |
|---|---:|---|
| ECP | 67（DEV 38＋OPS 29） | 65 applicable（2 defer） |
| Case | 13 | 6 remaining（7 V_B0＋2 realization 待 Case Owner） |
| 歷史矩陣 | 118 | 另帳，不重算 |
| FUO／ACC／WP | 6／12／6 | 原 ID 保留 |
| Host | 21 cells＋9 child | CODEX 7 V_B0；其餘 23 remaining |
| W2 | 12 cases | 10 effect＋1 read closure |
| W0 HOLD | 4 | 原 ID 保留 |

## 5｜依賴與 B0 出口

- B0 r5 Reader v3、freeze、tamper、reuse、C6/C7/C8 證據可直接 BIND。
- `B0-U05`（distinct principal）、其他 Host、R-12/S5、W2 ISSUED、W0 HOLD 為 B1 真前件。
- B0 不再廣泛重啟；只允許 fail-closed 接收差額。

## 6｜LastGood 與 rollback

- B0 r2–r5 immutable payload 保留；r5 manifest `c751e76c3cb236004ffcb3fa2b224f9a68212418ff63b221485852d71b21fbda`。
- 原 Z1/Z2/B0-MP 不改；S5 未切換。
- B1 失敗回退：不寫 canonical，刪 run-scoped 產物，回 r5。
