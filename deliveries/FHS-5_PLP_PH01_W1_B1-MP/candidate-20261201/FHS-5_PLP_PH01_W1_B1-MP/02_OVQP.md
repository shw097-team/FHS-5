# 02｜OVQP — B1 驗收

## 1｜範圍消歧

- **B1_NOW = 114** atoms：本輪施工／驗收對象。
- **B1_LATER = 17** atoms（W2 effect／S5／W0／W34）：不是 B1 完成條件，具名後置。
- 不以「131 全部完成」作 B1 出口；B1 出口只看 NOW 與原接受。

## 2｜五維 AND

| 維度 | B1_NOW 必要 |
|---|---|
| Outcome | 真 Consumer 使用原 clause／case 語義 |
| Requirements | 原 ID／child／NEG；ACC/FUO/WP 分母 |
| Implementation | 真 entry／version；非 mock |
| Governance | scope／SoD／no-forbidden |
| Evidence | 四前 pins＋raw＋Checker／Consumer |

## 3｜Case 分帳

- V_B0 7 PASS；realization 3（API-01／R3-01／HOST-01）；NOT_RUN 3（HERMES-01／R3-02／R3-04）。
- 6 remaining cases = 3 realization 待 Case Owner＋3 NOT_RUN。

## 4｜逐 atom 驗收（131）

| atom | phase | 必要證據 | 停止 |
|---|---|---|---|
| W1-ECP:DEV-ADP-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-ADP-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-ADP-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-ADP-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-APP-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-EFF-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-IDEM-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-IDEM-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-IDEM-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-OP-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-OP-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-OP-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-OP-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-OP-05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-OP-06 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PERM-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-POST-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-POST-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-POST-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-POST-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-POST-05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PRE-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PRE-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PRE-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PRE-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PRE-05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PROH-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PROH-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PROH-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-PROH-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-RB-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-RB-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-RB-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-RB-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-WS-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-WS-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-WS-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:DEV-WS-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-APP-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-CON-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-CON-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-CON-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-EFF-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-OP-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-OP-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-OP-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-OP-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-OP-05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-OP-06 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-POST-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-POST-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-POST-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-POST-05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-PRE-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-PRE-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-PRE-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-PRE-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-PRE-05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-RB-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-REC-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-REC-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-REC-03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-REC-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-RESUME-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ECP:OPS-STOP-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-CASE:W1-HOST-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-CASE:W1-HERMES-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-CASE:W1-API-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-CASE:W1-R3-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-CASE:W1-R3-02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-CASE:W1-R3-04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:ChatGPT:Selected | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:ChatGPT:Loaded | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:ChatGPT:Installed | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:ChatGPT:Bound | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:ChatGPT:Invoked | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:ChatGPT:ActualServed | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:ChatGPT:Consumed | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:Hermes:Selected | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:Hermes:Loaded | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:Hermes:Installed | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:Hermes:Bound | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:Hermes:Invoked | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:Hermes:ActualServed | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST:Hermes:Consumed | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST-CHILD:01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST-CHILD:02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST-CHILD:03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST-CHILD:04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST-CHILD:05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST-CHILD:06 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST-CHILD:07 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST-CHILD:08 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| HOST-CHILD:09 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-SOD:distinct-principal | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-PROJ:S5-switch | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-DEV-01 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-DEV-02 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-OPS-01 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-OPS-02 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-EFFECT-01 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-RUNNER-01 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-READ:W2-DELTA-01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-R3-01 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-R3-02 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-R3-03 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W2-EFFECT:W2-R3-04 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W0-HOLD:W0MP-H01 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W0-HOLD:W0MP-H02 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W0-HOLD:W0MP-H03 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W0-HOLD:W0MP-H08 | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W3:program | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W4:program | B1_LATER | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ACC:W1-A01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-FUO:P01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-WP:WM1-P01 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ACC:W1-A02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-FUO:P02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-WP:WM1-P02 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ACC:W1-A03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-FUO:P03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-WP:WM1-P03 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ACC:W1-A04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-FUO:P04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-WP:WM1-P04 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ACC:W1-A05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-FUO:P05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-WP:WM1-P05 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-ACC:W1-A06 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-FUO:P06 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |
| W1-WP:WM1-P06 | B1_NOW | raw＋expected＋first_fail＋consumer | 缺 raw／scope |

## 5｜非膨脹

- V_B0 15 只列同位；不以 count／ACK／hash-only。
- I 非固定空；ChangeCone 任一 surface 變更即回納。
