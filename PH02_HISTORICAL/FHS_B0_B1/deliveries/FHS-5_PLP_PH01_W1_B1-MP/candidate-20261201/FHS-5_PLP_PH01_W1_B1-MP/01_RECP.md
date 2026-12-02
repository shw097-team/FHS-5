# 01｜RECP — B1 施工合同

`candidate-20261201` · 131 atoms（NOW 114／LATER 17）

## 1｜共同邊界

- 只寫 `R\B1_WORK\<run_id>`；canonical 唯讀；`FIN_ORDER=DENY`。
- 每 operation：同入口／candidate／Oracle／scope；NEG 單變量；PC10 同根因 ≤2。
- B1_LATER 不在本輪施工（W2 effect／S5／W0／W34）。

## 2｜逐組配方

| B1-W1-ECP | 65 | W1 Case Owner | W1/check/run_cases_nf.py | raw＋Consumer＋NEG |
| B1-W1-CASES | 6 | W1 Case Owner | B0/impl/b0_case_runner.py | raw＋Consumer＋NEG |
| B1-W1-HOST | 23 | Host Owner | W1/impl/host_facade.py | raw＋Consumer＋NEG |
| B1-W1-SOD | 1 | Human Owner | B0/check/b0_harness.py | raw＋Consumer＋NEG |
| B1-W1-PROJ | 1 | PLP Owner | B0/impl/b0_b0mp_projection.py | raw＋Consumer＋NEG |
| B1-W2-EFFECT | 10 | Original Issuer | W1/check/w2_receiver.py | raw＋Consumer＋NEG |
| B1-W2-READ | 1 | W2 Owner | B0/impl/b0_case_consumer.py w2-read | raw＋Consumer＋NEG |
| B1-W0-HOLDS | 4 | W0 Case Owner | G3_20261127 w0_close | raw＋Consumer＋NEG |
| B1-W34 | 2 | PLP Release Owner | N/A | raw＋Consumer＋NEG |
| B1-W1-ACC | 6 | W1 Case Owner | W1/check/run_cases_nf.py | raw＋Consumer＋NEG |
| B1-W1-FUO | 6 | W1 Case Owner | W1/check/run_cases_nf.py | raw＋Consumer＋NEG |
| B1-W1-WP | 6 | W1 Case Owner | W1/check/run_cases_nf.py | raw＋Consumer＋NEG |

### 2.1 ECP／ACC／FUO／WP

- entry `W1/check/run_cases_nf.py`；原 ID／span 逐列見 §3。
- expected 取 frozen Oracle；不得改；缺 source／Oracle → `ECP_FIELD_UNBOUND`。
- ACC 6（W1-A01..06）／FUO 6（P01..06）／WP 6（WM1-P01..06）為原分母，不得以其他 6 個 ACC alias 重複計。

### 2.2 Case（6）

3 realization 待 Case Owner：API-01、R3-01、HOST-01；3 NOT_RUN：HERMES-01、R3-02、R3-04。
原 `executable=false` 不改。

### 2.3 Host（23）

14 其他 Host cell＋9 child；entry `W1/impl/host_facade.py`；缺 served raw 只停該格。

### 2.4 SOD／S5／W2／W0／W34

SOD=distinct principal；S5=另案；W2 只 READ/DRAFT（10 effect 不入）；W0 4 HOLD；W34 後波。

## 3｜逐 atom（131）

| atom | phase | predicate | owner | entry | source line／fixture |
|---|---|---|---|---|---|
| W1-ECP:DEV-ADP-01 | B1_NOW | DEV-ADP-01 | W1 Case Owner | W1/check/run_cases_nf.py | 147 |
| W1-ECP:DEV-ADP-02 | B1_NOW | DEV-ADP-02 | W1 Case Owner | W1/check/run_cases_nf.py | 148 |
| W1-ECP:DEV-ADP-03 | B1_NOW | DEV-ADP-03 | W1 Case Owner | W1/check/run_cases_nf.py | 149 |
| W1-ECP:DEV-ADP-04 | B1_NOW | DEV-ADP-04 | W1 Case Owner | W1/check/run_cases_nf.py | 150 |
| W1-ECP:DEV-APP-01 | B1_NOW | DEV-APP-01 | W1 Case Owner | W1/check/run_cases_nf.py | 126 |
| W1-ECP:DEV-EFF-01 | B1_NOW | DEV-EFF-01 | W1 Case Owner | W1/check/run_cases_nf.py | 127 |
| W1-ECP:DEV-IDEM-01 | B1_NOW | DEV-IDEM-01 | W1 Case Owner | W1/check/run_cases_nf.py | 160 |
| W1-ECP:DEV-IDEM-02 | B1_NOW | DEV-IDEM-02 | W1 Case Owner | W1/check/run_cases_nf.py | 161 |
| W1-ECP:DEV-IDEM-03 | B1_NOW | DEV-IDEM-03 | W1 Case Owner | W1/check/run_cases_nf.py | 162 |
| W1-ECP:DEV-OP-01 | B1_NOW | DEV-OP-01 | W1 Case Owner | W1/check/run_cases_nf.py | 141 |
| W1-ECP:DEV-OP-02 | B1_NOW | DEV-OP-02 | W1 Case Owner | W1/check/run_cases_nf.py | 142 |
| W1-ECP:DEV-OP-03 | B1_NOW | DEV-OP-03 | W1 Case Owner | W1/check/run_cases_nf.py | 143 |
| W1-ECP:DEV-OP-04 | B1_NOW | DEV-OP-04 | W1 Case Owner | W1/check/run_cases_nf.py | 144 |
| W1-ECP:DEV-OP-05 | B1_NOW | DEV-OP-05 | W1 Case Owner | W1/check/run_cases_nf.py | 145 |
| W1-ECP:DEV-OP-06 | B1_NOW | DEV-OP-06 | W1 Case Owner | W1/check/run_cases_nf.py | 146 |
| W1-ECP:DEV-PERM-01 | B1_NOW | DEV-PERM-01 | W1 Case Owner | W1/check/run_cases_nf.py | 163 |
| W1-ECP:DEV-POST-01 | B1_NOW | DEV-POST-01 | W1 Case Owner | W1/check/run_cases_nf.py | 151 |
| W1-ECP:DEV-POST-02 | B1_NOW | DEV-POST-02 | W1 Case Owner | W1/check/run_cases_nf.py | 152 |
| W1-ECP:DEV-POST-03 | B1_NOW | DEV-POST-03 | W1 Case Owner | W1/check/run_cases_nf.py | 153 |
| W1-ECP:DEV-POST-04 | B1_NOW | DEV-POST-04 | W1 Case Owner | W1/check/run_cases_nf.py | 154 |
| W1-ECP:DEV-POST-05 | B1_NOW | DEV-POST-05 | W1 Case Owner | W1/check/run_cases_nf.py | 155 |
| W1-ECP:DEV-PRE-01 | B1_NOW | DEV-PRE-01 | W1 Case Owner | W1/check/run_cases_nf.py | 128 |
| W1-ECP:DEV-PRE-02 | B1_NOW | DEV-PRE-02 | W1 Case Owner | W1/check/run_cases_nf.py | 129 |
| W1-ECP:DEV-PRE-03 | B1_NOW | DEV-PRE-03 | W1 Case Owner | W1/check/run_cases_nf.py | 130 |
| W1-ECP:DEV-PRE-04 | B1_NOW | DEV-PRE-04 | W1 Case Owner | W1/check/run_cases_nf.py | 131 |
| W1-ECP:DEV-PRE-05 | B1_NOW | DEV-PRE-05 | W1 Case Owner | W1/check/run_cases_nf.py | 132 |
| W1-ECP:DEV-PROH-01 | B1_NOW | DEV-PROH-01 | W1 Case Owner | W1/check/run_cases_nf.py | 137 |
| W1-ECP:DEV-PROH-02 | B1_NOW | DEV-PROH-02 | W1 Case Owner | W1/check/run_cases_nf.py | 138 |
| W1-ECP:DEV-PROH-03 | B1_NOW | DEV-PROH-03 | W1 Case Owner | W1/check/run_cases_nf.py | 139 |
| W1-ECP:DEV-PROH-04 | B1_NOW | DEV-PROH-04 | W1 Case Owner | W1/check/run_cases_nf.py | 140 |
| W1-ECP:DEV-RB-01 | B1_NOW | DEV-RB-01 | W1 Case Owner | W1/check/run_cases_nf.py | 156 |
| W1-ECP:DEV-RB-02 | B1_NOW | DEV-RB-02 | W1 Case Owner | W1/check/run_cases_nf.py | 157 |
| W1-ECP:DEV-RB-03 | B1_NOW | DEV-RB-03 | W1 Case Owner | W1/check/run_cases_nf.py | 158 |
| W1-ECP:DEV-RB-04 | B1_NOW | DEV-RB-04 | W1 Case Owner | W1/check/run_cases_nf.py | 159 |
| W1-ECP:DEV-WS-01 | B1_NOW | DEV-WS-01 | W1 Case Owner | W1/check/run_cases_nf.py | 133 |
| W1-ECP:DEV-WS-02 | B1_NOW | DEV-WS-02 | W1 Case Owner | W1/check/run_cases_nf.py | 134 |
| W1-ECP:DEV-WS-03 | B1_NOW | DEV-WS-03 | W1 Case Owner | W1/check/run_cases_nf.py | 135 |
| W1-ECP:DEV-WS-04 | B1_NOW | DEV-WS-04 | W1 Case Owner | W1/check/run_cases_nf.py | 136 |
| W1-ECP:OPS-APP-01 | B1_NOW | OPS-APP-01 | W1 Case Owner | W1/check/run_cases_nf.py | 108 |
| W1-ECP:OPS-CON-01 | B1_NOW | OPS-CON-01 | W1 Case Owner | W1/check/run_cases_nf.py | 115 |
| W1-ECP:OPS-CON-02 | B1_NOW | OPS-CON-02 | W1 Case Owner | W1/check/run_cases_nf.py | 116 |
| W1-ECP:OPS-CON-03 | B1_NOW | OPS-CON-03 | W1 Case Owner | W1/check/run_cases_nf.py | 117 |
| W1-ECP:OPS-EFF-01 | B1_NOW | OPS-EFF-01 | W1 Case Owner | W1/check/run_cases_nf.py | 109 |
| W1-ECP:OPS-OP-01 | B1_NOW | OPS-OP-01 | W1 Case Owner | W1/check/run_cases_nf.py | 118 |
| W1-ECP:OPS-OP-02 | B1_NOW | OPS-OP-02 | W1 Case Owner | W1/check/run_cases_nf.py | 119 |
| W1-ECP:OPS-OP-03 | B1_NOW | OPS-OP-03 | W1 Case Owner | W1/check/run_cases_nf.py | 120 |
| W1-ECP:OPS-OP-04 | B1_NOW | OPS-OP-04 | W1 Case Owner | W1/check/run_cases_nf.py | 121 |
| W1-ECP:OPS-OP-05 | B1_NOW | OPS-OP-05 | W1 Case Owner | W1/check/run_cases_nf.py | 122 |
| W1-ECP:OPS-OP-06 | B1_NOW | OPS-OP-06 | W1 Case Owner | W1/check/run_cases_nf.py | 123 |
| W1-ECP:OPS-POST-01 | B1_NOW | OPS-POST-01 | W1 Case Owner | W1/check/run_cases_nf.py | 124 |
| W1-ECP:OPS-POST-02 | B1_NOW | OPS-POST-02 | W1 Case Owner | W1/check/run_cases_nf.py | 125 |
| W1-ECP:OPS-POST-03 | B1_NOW | OPS-POST-03 | W1 Case Owner | W1/check/run_cases_nf.py | 126 |
| W1-ECP:OPS-POST-05 | B1_NOW | OPS-POST-05 | W1 Case Owner | W1/check/run_cases_nf.py | 128 |
| W1-ECP:OPS-PRE-01 | B1_NOW | OPS-PRE-01 | W1 Case Owner | W1/check/run_cases_nf.py | 110 |
| W1-ECP:OPS-PRE-02 | B1_NOW | OPS-PRE-02 | W1 Case Owner | W1/check/run_cases_nf.py | 111 |
| W1-ECP:OPS-PRE-03 | B1_NOW | OPS-PRE-03 | W1 Case Owner | W1/check/run_cases_nf.py | 112 |
| W1-ECP:OPS-PRE-04 | B1_NOW | OPS-PRE-04 | W1 Case Owner | W1/check/run_cases_nf.py | 113 |
| W1-ECP:OPS-PRE-05 | B1_NOW | OPS-PRE-05 | W1 Case Owner | W1/check/run_cases_nf.py | 114 |
| W1-ECP:OPS-RB-02 | B1_NOW | OPS-RB-02 | W1 Case Owner | W1/check/run_cases_nf.py | 130 |
| W1-ECP:OPS-REC-01 | B1_NOW | OPS-REC-01 | W1 Case Owner | W1/check/run_cases_nf.py | 131 |
| W1-ECP:OPS-REC-02 | B1_NOW | OPS-REC-02 | W1 Case Owner | W1/check/run_cases_nf.py | 132 |
| W1-ECP:OPS-REC-03 | B1_NOW | OPS-REC-03 | W1 Case Owner | W1/check/run_cases_nf.py | 133 |
| W1-ECP:OPS-REC-04 | B1_NOW | OPS-REC-04 | W1 Case Owner | W1/check/run_cases_nf.py | 134 |
| W1-ECP:OPS-RESUME-01 | B1_NOW | OPS-RESUME-01 | W1 Case Owner | W1/check/run_cases_nf.py | 136 |
| W1-ECP:OPS-STOP-01 | B1_NOW | OPS-STOP-01 | W1 Case Owner | W1/check/run_cases_nf.py | 135 |
| W1-CASE:W1-HOST-01 | B1_NOW | W1-HOST-01 | W1 Case Owner | B0/impl/b0_case_runner.py | - |
| W1-CASE:W1-HERMES-01 | B1_NOW | W1-HERMES-01 | W1 Case Owner | B0/impl/b0_case_runner.py | - |
| W1-CASE:W1-API-01 | B1_NOW | W1-API-01 | W1 Case Owner | B0/impl/b0_case_runner.py | - |
| W1-CASE:W1-R3-01 | B1_NOW | W1-R3-01 | W1 Case Owner | B0/impl/b0_case_runner.py | - |
| W1-CASE:W1-R3-02 | B1_NOW | W1-R3-02 | W1 Case Owner | B0/impl/b0_case_runner.py | - |
| W1-CASE:W1-R3-04 | B1_NOW | W1-R3-04 | W1 Case Owner | B0/impl/b0_case_runner.py | - |
| HOST:ChatGPT:Selected | B1_NOW | ChatGPT/Selected | Host Owner | W1/impl/host_facade.py | - |
| HOST:ChatGPT:Loaded | B1_NOW | ChatGPT/Loaded | Host Owner | W1/impl/host_facade.py | - |
| HOST:ChatGPT:Installed | B1_NOW | ChatGPT/Installed | Host Owner | W1/impl/host_facade.py | - |
| HOST:ChatGPT:Bound | B1_NOW | ChatGPT/Bound | Host Owner | W1/impl/host_facade.py | - |
| HOST:ChatGPT:Invoked | B1_NOW | ChatGPT/Invoked | Host Owner | W1/impl/host_facade.py | - |
| HOST:ChatGPT:ActualServed | B1_NOW | ChatGPT/ActualServed | Host Owner | W1/impl/host_facade.py | - |
| HOST:ChatGPT:Consumed | B1_NOW | ChatGPT/Consumed | Host Owner | W1/impl/host_facade.py | - |
| HOST:Hermes:Selected | B1_NOW | Hermes/Selected | Host Owner | W1/impl/host_facade.py | - |
| HOST:Hermes:Loaded | B1_NOW | Hermes/Loaded | Host Owner | W1/impl/host_facade.py | - |
| HOST:Hermes:Installed | B1_NOW | Hermes/Installed | Host Owner | W1/impl/host_facade.py | - |
| HOST:Hermes:Bound | B1_NOW | Hermes/Bound | Host Owner | W1/impl/host_facade.py | - |
| HOST:Hermes:Invoked | B1_NOW | Hermes/Invoked | Host Owner | W1/impl/host_facade.py | - |
| HOST:Hermes:ActualServed | B1_NOW | Hermes/ActualServed | Host Owner | W1/impl/host_facade.py | - |
| HOST:Hermes:Consumed | B1_NOW | Hermes/Consumed | Host Owner | W1/impl/host_facade.py | - |
| HOST-CHILD:01 | B1_NOW | child-01 | Host Owner | W1/check/run_host_nf.py | - |
| HOST-CHILD:02 | B1_NOW | child-02 | Host Owner | W1/check/run_host_nf.py | - |
| HOST-CHILD:03 | B1_NOW | child-03 | Host Owner | W1/check/run_host_nf.py | - |
| HOST-CHILD:04 | B1_NOW | child-04 | Host Owner | W1/check/run_host_nf.py | - |
| HOST-CHILD:05 | B1_NOW | child-05 | Host Owner | W1/check/run_host_nf.py | - |
| HOST-CHILD:06 | B1_NOW | child-06 | Host Owner | W1/check/run_host_nf.py | - |
| HOST-CHILD:07 | B1_NOW | child-07 | Host Owner | W1/check/run_host_nf.py | - |
| HOST-CHILD:08 | B1_NOW | child-08 | Host Owner | W1/check/run_host_nf.py | - |
| HOST-CHILD:09 | B1_NOW | child-09 | Host Owner | W1/check/run_host_nf.py | - |
| W1-SOD:distinct-principal | B1_NOW | distinct Checker/Consumer principal | Human Owner | B0/check/b0_harness.py | - |
| W1-PROJ:S5-switch | B1_LATER | 3+2 shadow to canonical S5 | PLP Owner | B0/impl/b0_b0mp_projection.py | - |
| W2-EFFECT:W2-DEV-01 | B1_LATER | W2-DEV-01 | Original Issuer | W1/check/w2_receiver.py | - |
| W2-EFFECT:W2-DEV-02 | B1_LATER | W2-DEV-02 | Original Issuer | W1/check/w2_receiver.py | - |
| W2-EFFECT:W2-OPS-01 | B1_LATER | W2-OPS-01 | Original Issuer | W1/check/w2_receiver.py | - |
| W2-EFFECT:W2-OPS-02 | B1_LATER | W2-OPS-02 | Original Issuer | W1/check/w2_receiver.py | - |
| W2-EFFECT:W2-EFFECT-01 | B1_LATER | W2-EFFECT-01 | Original Issuer | W1/check/w2_receiver.py | - |
| W2-EFFECT:W2-RUNNER-01 | B1_LATER | W2-RUNNER-01 | Original Issuer | W1/check/w2_receiver.py | - |
| W2-READ:W2-DELTA-01 | B1_NOW | W2-DELTA-01 | W2 Owner | B0/impl/b0_case_consumer.py w2-read | - |
| W2-EFFECT:W2-R3-01 | B1_LATER | W2-R3-01 | Original Issuer | W1/check/w2_receiver.py | - |
| W2-EFFECT:W2-R3-02 | B1_LATER | W2-R3-02 | Original Issuer | W1/check/w2_receiver.py | - |
| W2-EFFECT:W2-R3-03 | B1_LATER | W2-R3-03 | Original Issuer | W1/check/w2_receiver.py | - |
| W2-EFFECT:W2-R3-04 | B1_LATER | W2-R3-04 | Original Issuer | W1/check/w2_receiver.py | - |
| W0-HOLD:W0MP-H01 | B1_LATER | W0MP-H01 | W0 Case Owner | G3_20261127 w0_close | - |
| W0-HOLD:W0MP-H02 | B1_LATER | W0MP-H02 | W0 Case Owner | G3_20261127 w0_close | - |
| W0-HOLD:W0MP-H03 | B1_LATER | W0MP-H03 | W0 Case Owner | G3_20261127 w0_close | - |
| W0-HOLD:W0MP-H08 | B1_LATER | W0MP-H08 | W0 Case Owner | G3_20261127 w0_close | - |
| W3:program | B1_LATER | W3 | PLP Release Owner | N/A | - |
| W4:program | B1_LATER | W4 | PLP Release Owner | N/A | - |
| W1-ACC:W1-A01 | B1_NOW | W1-A01 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-FUO:P01 | B1_NOW | P01 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-WP:WM1-P01 | B1_NOW | WM1-P01 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-ACC:W1-A02 | B1_NOW | W1-A02 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-FUO:P02 | B1_NOW | P02 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-WP:WM1-P02 | B1_NOW | WM1-P02 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-ACC:W1-A03 | B1_NOW | W1-A03 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-FUO:P03 | B1_NOW | P03 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-WP:WM1-P03 | B1_NOW | WM1-P03 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-ACC:W1-A04 | B1_NOW | W1-A04 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-FUO:P04 | B1_NOW | P04 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-WP:WM1-P04 | B1_NOW | WM1-P04 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-ACC:W1-A05 | B1_NOW | W1-A05 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-FUO:P05 | B1_NOW | P05 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-WP:WM1-P05 | B1_NOW | WM1-P05 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-ACC:W1-A06 | B1_NOW | W1-A06 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-FUO:P06 | B1_NOW | P06 | W1 Case Owner | W1/check/run_cases_nf.py | - |
| W1-WP:WM1-P06 | B1_NOW | WM1-P06 | W1 Case Owner | W1/check/run_cases_nf.py | - |

## 4｜WriteSet

| 動作 | WriteSet |
|---|---|
| read | [] |
| run | run root |
| canonical | 禁止 |
