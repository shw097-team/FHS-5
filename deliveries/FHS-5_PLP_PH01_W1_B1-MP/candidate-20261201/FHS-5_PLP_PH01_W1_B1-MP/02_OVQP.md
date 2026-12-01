# 02｜OVQP — B1 驗收

## 1｜五維 AND

| 維度 | B1 必要 |
|---|---|
| Outcome | 真 Consumer 使用原 clause／case 語義 |
| Requirements | 113 atoms 逐義；原 ID／child／NEG／Exception 不縮 |
| Implementation | 真 callable／entry／version；非 mock |
| Governance | scope／authority／SoD／no-forbidden |
| Evidence | 四前 pins＋後生 raw＋Checker／Consumer 分帳 |

## 2｜Case 與 V_B0

- V_B0 7 案：HOST-02/03、ABI-01/02、SEC-01、R3-03/05（`PASS`，E4/r2 同位）。
- realization：API-01（BUILD-02）、R3-01（BUILD-03）、HOST-01（supplemental）。
- remaining 6：4 未複製＋2 原接受待 Case Owner。
- 原 Oracle `executable=false` 保持；不得改 expected。

## 3｜每組驗收 gate

| B1-W1-ECP | 65 | POS＋單變量 NEG＋Consumer | raw＋scope echo＋readback |
| B1-W1-CASES | 6 | POS＋單變量 NEG＋Consumer | raw＋scope echo＋readback |
| B1-W1-HOST | 23 | POS＋單變量 NEG＋Consumer | raw＋scope echo＋readback |
| B1-W1-SOD | 1 | POS＋單變量 NEG＋Consumer | raw＋scope echo＋readback |
| B1-W1-PROJ | 1 | POS＋單變量 NEG＋Consumer | raw＋scope echo＋readback |
| B1-W2-EFFECT | 10 | POS＋單變量 NEG＋Consumer | raw＋scope echo＋readback |
| B1-W2-READ | 1 | POS＋單變量 NEG＋Consumer | raw＋scope echo＋readback |
| B1-W0-HOLDS | 4 | POS＋單變量 NEG＋Consumer | raw＋scope echo＋readback |
| B1-W34 | 2 | POS＋單變量 NEG＋Consumer | raw＋scope echo＋readback |

## 4｜Checker／Consumer

- Checker 讀 frozen expected＋raw；輸出 candidate/oracle/raw 三 pin。
- Consumer fresh process 讀 verified bytes；輸出 action／target／used fields／digest／scope echo。
- 同 principal 只 `AUTHOR_SELF_CHECK`；獨立接受需 distinct principal。

## 5｜Final qualification

`SCOPED_B1_QUALIFIED` 需：113 atoms 完成／原接受成立／Checker＋Consumer 分責。
不足則 `PARTIAL`／`HOLD`，具名 blocker。

## 6｜逐 atom 驗收（113）

| atom | 必要證據 | Consumer | 停止 |
|---|---|---|---|
| W1-ECP:DEV-ADP-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-ADP-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-ADP-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-ADP-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-APP-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-EFF-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-IDEM-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-IDEM-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-IDEM-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-OP-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-OP-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-OP-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-OP-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-OP-05 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-OP-06 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PERM-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-POST-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-POST-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-POST-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-POST-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-POST-05 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PRE-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PRE-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PRE-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PRE-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PRE-05 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PROH-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PROH-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PROH-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-PROH-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-RB-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-RB-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-RB-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-RB-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-WS-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-WS-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-WS-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:DEV-WS-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-APP-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-CON-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-CON-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-CON-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-EFF-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-OP-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-OP-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-OP-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-OP-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-OP-05 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-OP-06 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-POST-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-POST-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-POST-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-POST-05 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-PRE-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-PRE-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-PRE-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-PRE-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-PRE-05 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-RB-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-REC-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-REC-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-REC-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-REC-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-RESUME-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-ECP:OPS-STOP-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-CASE:W1-HOST-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-CASE:W1-HERMES-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-CASE:W1-API-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-CASE:W1-R3-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-CASE:W1-R3-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-CASE:W1-R3-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:ChatGPT:Selected | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:ChatGPT:Loaded | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:ChatGPT:Installed | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:ChatGPT:Bound | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:ChatGPT:Invoked | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:ChatGPT:ActualServed | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:ChatGPT:Consumed | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:Hermes:Selected | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:Hermes:Loaded | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:Hermes:Installed | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:Hermes:Bound | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:Hermes:Invoked | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:Hermes:ActualServed | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST:Hermes:Consumed | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST-CHILD:01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST-CHILD:02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST-CHILD:03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST-CHILD:04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST-CHILD:05 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST-CHILD:06 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST-CHILD:07 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST-CHILD:08 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| HOST-CHILD:09 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-SOD:distinct-principal | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W1-PROJ:S5-switch | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-DEV-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-DEV-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-OPS-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-OPS-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-EFFECT-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-RUNNER-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-READ:W2-DELTA-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-R3-01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-R3-02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-R3-03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W2-EFFECT:W2-R3-04 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W0-HOLD:W0MP-H01 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W0-HOLD:W0MP-H02 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W0-HOLD:W0MP-H03 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W0-HOLD:W0MP-H08 | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W3:program | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |
| W4:program | raw＋expected＋first_fail | fresh parse/use/readback | 缺 raw／scope 不符 |

## 7｜非膨脹

- 不以 PASS label、count、ACK、hash-only 代 D3。
- V_B0 只列 15 個真同位 atom；其餘不得升格。
- `I` 非固定空：source pin 變更即回納。
