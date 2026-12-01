# 01｜RECP — B1 施工配方

`FHS5-PLP/PH01/W1/B1-MP` · candidate-20261201 · 113 atoms

## 1｜共同邊界

- 只寫 `R\B1_WORK\<run_id>`；canonical 唯讀。
- 每 operation：同入口、同 candidate／Oracle／fixture／scope；NEG 單變量。
- `FIN_ORDER=DENY`；無 protected effect；W2 只 READ/DRAFT。
- PC10：同根因最多 2 次有新材料的修補；read retry ≤1；UNKNOWN 先 reconcile。

## 2｜逐組配方

### 2.1 B1-W1-ECP（65）

| 欄 | 內容 |
|---|---|
| entry | `W1/check/run_cases_nf.py`（DEV/OPS 38＋29 結構） |
| 輸入 | Z1 05 `W1-G3-PCNF-r2`；r5 catalog |
| 輸出 | 每 ECP：expected／actual／first_fail／raw／consumer |
| WriteSet | run root only |
| Consumer | fresh process 讀 raw 並回欄位 |
| NEG | 缺欄／錯 source／錯 scope → `ECP_FIELD_UNBOUND` |
| FirstFail | 欄位缺失或 source 不符；`PASS` 不可由 count 代替 |

### 2.2 B1-W1-CASES（6）

剩餘：4 未複製（HOST-01 已 realization、HERMES-01、R3-02、R3-04）＋API-01／R3-01 原接受待 Case Owner。
entry `B0/impl/b0_case_runner.py`；原 Oracle 不改；`executable=false` 保留。

### 2.3 B1-W1-HOST（23）

14 其他 Host cell＋9 child。entry `W1/impl/host_facade.py`；每 cell 需 host entry／served／consumed raw；skill-only→`HOST_PENDING`；exit0→`SERVED_UNVERIFIED`；cross-host→`HOST_ABI_DRIFT`。

### 2.4 B1-W1-SOD（1）

distinct Checker／Consumer principal；同 principal 只記 `AUTHOR_SELF_CHECK`；不得以子代理代替。

### 2.5 B1-W1-PROJ（1）

S5 3+2→canonical 切換；需另案具權採納；B1 不切 ABI。

### 2.6 B1-W2-EFFECT（10）／B1-W2-READ（1）

W2-05/06 ISSUED 前只 READ/DRAFT；selector 七鍵；`W2-NF-01`；effect=0。

### 2.7 B1-W0-HOLDS（4）

H01/H02/H03/H08；不重開 W0；只解阻 B0/B1 依賴。

### 2.8 B1-W34（2）

W3 Challenge/FAR、W4 Independent/Release；後波，不進 W1 施工。

## 3｜逐 atom 配方（113）

| atom | predicate | owner | entry | authority |
|---|---|---|---|---|
| W1-ECP:DEV-ADP-01 | DEV-ADP-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-ADP-02 | DEV-ADP-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-ADP-03 | DEV-ADP-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-ADP-04 | DEV-ADP-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-APP-01 | DEV-APP-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-EFF-01 | DEV-EFF-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-IDEM-01 | DEV-IDEM-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-IDEM-02 | DEV-IDEM-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-IDEM-03 | DEV-IDEM-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-OP-01 | DEV-OP-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-OP-02 | DEV-OP-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-OP-03 | DEV-OP-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-OP-04 | DEV-OP-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-OP-05 | DEV-OP-05 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-OP-06 | DEV-OP-06 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PERM-01 | DEV-PERM-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-POST-01 | DEV-POST-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-POST-02 | DEV-POST-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-POST-03 | DEV-POST-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-POST-04 | DEV-POST-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-POST-05 | DEV-POST-05 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PRE-01 | DEV-PRE-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PRE-02 | DEV-PRE-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PRE-03 | DEV-PRE-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PRE-04 | DEV-PRE-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PRE-05 | DEV-PRE-05 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PROH-01 | DEV-PROH-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PROH-02 | DEV-PROH-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PROH-03 | DEV-PROH-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-PROH-04 | DEV-PROH-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-RB-01 | DEV-RB-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-RB-02 | DEV-RB-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-RB-03 | DEV-RB-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-RB-04 | DEV-RB-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-WS-01 | DEV-WS-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-WS-02 | DEV-WS-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-WS-03 | DEV-WS-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:DEV-WS-04 | DEV-WS-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-APP-01 | OPS-APP-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-CON-01 | OPS-CON-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-CON-02 | OPS-CON-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-CON-03 | OPS-CON-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-EFF-01 | OPS-EFF-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-OP-01 | OPS-OP-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-OP-02 | OPS-OP-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-OP-03 | OPS-OP-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-OP-04 | OPS-OP-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-OP-05 | OPS-OP-05 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-OP-06 | OPS-OP-06 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-POST-01 | OPS-POST-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-POST-02 | OPS-POST-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-POST-03 | OPS-POST-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-POST-05 | OPS-POST-05 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-PRE-01 | OPS-PRE-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-PRE-02 | OPS-PRE-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-PRE-03 | OPS-PRE-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-PRE-04 | OPS-PRE-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-PRE-05 | OPS-PRE-05 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-RB-02 | OPS-RB-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-REC-01 | OPS-REC-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-REC-02 | OPS-REC-02 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-REC-03 | OPS-REC-03 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-REC-04 | OPS-REC-04 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-RESUME-01 | OPS-RESUME-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-ECP:OPS-STOP-01 | OPS-STOP-01 | W1 Case Owner | W1/check/run_cases_nf.py | W1 full-wave grant |
| W1-CASE:W1-HOST-01 | W1-HOST-01 | W1 Case Owner | B0/impl/b0_case_runner.py | Oracle realization freeze or original ac |
| W1-CASE:W1-HERMES-01 | W1-HERMES-01 | W1 Case Owner | B0/impl/b0_case_runner.py | Oracle realization freeze or original ac |
| W1-CASE:W1-API-01 | W1-API-01 | W1 Case Owner | B0/impl/b0_case_runner.py | Oracle realization freeze or original ac |
| W1-CASE:W1-R3-01 | W1-R3-01 | W1 Case Owner | B0/impl/b0_case_runner.py | Oracle realization freeze or original ac |
| W1-CASE:W1-R3-02 | W1-R3-02 | W1 Case Owner | B0/impl/b0_case_runner.py | Oracle realization freeze or original ac |
| W1-CASE:W1-R3-04 | W1-R3-04 | W1 Case Owner | B0/impl/b0_case_runner.py | Oracle realization freeze or original ac |
| HOST:ChatGPT:Selected | ChatGPT/Selected | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:ChatGPT:Loaded | ChatGPT/Loaded | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:ChatGPT:Installed | ChatGPT/Installed | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:ChatGPT:Bound | ChatGPT/Bound | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:ChatGPT:Invoked | ChatGPT/Invoked | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:ChatGPT:ActualServed | ChatGPT/ActualServed | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:ChatGPT:Consumed | ChatGPT/Consumed | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:Hermes:Selected | Hermes/Selected | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:Hermes:Loaded | Hermes/Loaded | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:Hermes:Installed | Hermes/Installed | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:Hermes:Bound | Hermes/Bound | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:Hermes:Invoked | Hermes/Invoked | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:Hermes:ActualServed | Hermes/ActualServed | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST:Hermes:Consumed | Hermes/Consumed | Host Owner | W1/impl/host_facade.py | Host entry + served raw |
| HOST-CHILD:01 | child-01 | Host Owner | W1/check/run_host_nf.py | child raw |
| HOST-CHILD:02 | child-02 | Host Owner | W1/check/run_host_nf.py | child raw |
| HOST-CHILD:03 | child-03 | Host Owner | W1/check/run_host_nf.py | child raw |
| HOST-CHILD:04 | child-04 | Host Owner | W1/check/run_host_nf.py | child raw |
| HOST-CHILD:05 | child-05 | Host Owner | W1/check/run_host_nf.py | child raw |
| HOST-CHILD:06 | child-06 | Host Owner | W1/check/run_host_nf.py | child raw |
| HOST-CHILD:07 | child-07 | Host Owner | W1/check/run_host_nf.py | child raw |
| HOST-CHILD:08 | child-08 | Host Owner | W1/check/run_host_nf.py | child raw |
| HOST-CHILD:09 | child-09 | Host Owner | W1/check/run_host_nf.py | child raw |
| W1-SOD:distinct-principal | distinct Checker/Consumer principal | Human Owner | B0/check/b0_harness.py | B0-U05 |
| W1-PROJ:S5-switch | 3+2 shadow to canonical S5 | PLP Owner | B0/impl/b0_b0mp_projection.py | separate S5 adoption |
| W2-EFFECT:W2-DEV-01 | W2-DEV-01 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W2-EFFECT:W2-DEV-02 | W2-DEV-02 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W2-EFFECT:W2-OPS-01 | W2-OPS-01 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W2-EFFECT:W2-OPS-02 | W2-OPS-02 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W2-EFFECT:W2-EFFECT-01 | W2-EFFECT-01 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W2-EFFECT:W2-RUNNER-01 | W2-RUNNER-01 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W2-READ:W2-DELTA-01 | W2-DELTA-01 | W2 Owner | B0/impl/b0_case_consumer.py w2-read | READ/DRAFT |
| W2-EFFECT:W2-R3-01 | W2-R3-01 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W2-EFFECT:W2-R3-02 | W2-R3-02 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W2-EFFECT:W2-R3-03 | W2-R3-03 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W2-EFFECT:W2-R3-04 | W2-R3-04 | Original Issuer | W1/check/w2_receiver.py | W2-05/W2-06 ISSUED grant |
| W0-HOLD:W0MP-H01 | W0MP-H01 | W0 Case Owner | G3_20261127 w0_close | W0 remediation |
| W0-HOLD:W0MP-H02 | W0MP-H02 | W0 Case Owner | G3_20261127 w0_close | W0 remediation |
| W0-HOLD:W0MP-H03 | W0MP-H03 | W0 Case Owner | G3_20261127 w0_close | W0 remediation |
| W0-HOLD:W0MP-H08 | W0MP-H08 | W0 Case Owner | G3_20261127 w0_close | W0 remediation |
| W3:program | W3 | PLP Release Owner | N/A | W3 admission |
| W4:program | W4 | PLP Release Owner | N/A | W4 admission |

## 4｜WriteSet／preimage

| 動作 | WriteSet | preimage |
|---|---|---|
| B1 讀 | [] | pack pins |
| B1 run | `R\B1_WORK\<run>` | run root absent |
| B1 receipt | run root | previous receipt sha |
| canonical | 禁止 | n/a |

## 4｜Resume

每個 atom 的 `owner／authority／entry／oracle` 見 `assets/B1_READBACK_r5.json.remaining_atoms`。
停止條件：缺 principal／grant／Host raw → 只停受影；同根因 2 次無新材料 → PARK。
