# B1 接收對帳（r5／113 vs B1-MP v2／131）

## 身分

- r6 final payload：`fcfbc9d5c263e5cbeb56a3a1c97dddc88c5ab5b9f5e5fe034d2a120413833bca`
- B1-MP candidate：`df5459780de3394fc2ce87dd5056e13ac94578e0c9d5d6631b24c7077bab1abe`
- 狀態：`CANDIDATE_NOT_ADOPTED`；本對帳不採納、不改寫候選。

## 正確算術

| 口徑 | R_total | applicable | reasoned N/A | remaining | V_B0 |
|---|---:|---:|---:|---:|---:|
| r5 B0 baseline | 130 | 128 | 2 | 113 | 15 |
| B1-MP 宣告 | 146 | 144 | 2 | 131 | 15 |
| B1-MP 自身修正（N/A 不在 R 內） | 146 | **146** | 2（R 外） | 131 | 15 |
| r5 ∪ B1-MP（按 ID） | **148** | **146** | 2 | 131 | 15 |

**錯在哪裡：** B1-MP 的 131 rows 全部 `applies=true`；131＋15＝146。
它沒有把 2 個 N/A rows 放進這 146 行，卻又從 applicable 再減 2，得到 144。
若 2 N/A 在 R 外，applicable 必須是 146；若在 R 內，R_total 必須是 148。
`146／144` 不可能同時成立。

## 113 與 131 不是同一分母

- r5 remaining = 113。
- B1-MP remaining = 131。
- 差 = 18，全部是新增的 W1 ACC／FUO／WP atoms：

- `W1-ACC:W1-A01`
- `W1-ACC:W1-A02`
- `W1-ACC:W1-A03`
- `W1-ACC:W1-A04`
- `W1-ACC:W1-A05`
- `W1-ACC:W1-A06`
- `W1-FUO:P01`
- `W1-FUO:P02`
- `W1-FUO:P03`
- `W1-FUO:P04`
- `W1-FUO:P05`
- `W1-FUO:P06`
- `W1-WP:WM1-P01`
- `W1-WP:WM1-P02`
- `W1-WP:WM1-P03`
- `W1-WP:WM1-P04`
- `W1-WP:WM1-P05`
- `W1-WP:WM1-P06`

因此 131 是**較廣的 B1 denominator**，不是「修正後的 113」。
B0 的 r5 113 必須保留為歷史基線；B1-MP 131 只能作候選 R，不得回寫 B0。

## 被省略的 r5 IDs

候選 rows 未列 15 個 V_B0 身分及 2 個 N/A 身分，只保留 V_B0 的計數：

- `HOST:CODEX:ActualServed`
- `HOST:CODEX:Bound`
- `HOST:CODEX:Consumed`
- `HOST:CODEX:Installed`
- `HOST:CODEX:Invoked`
- `HOST:CODEX:Loaded`
- `HOST:CODEX:Selected`
- `W1-CASE:W1-ABI-01`
- `W1-CASE:W1-ABI-02`
- `W1-CASE:W1-HOST-02`
- `W1-CASE:W1-HOST-03`
- `W1-CASE:W1-R3-03`
- `W1-CASE:W1-R3-05`
- `W1-CASE:W1-SEC-01`
- `W1-ECP:OPS-POST-04`
- `W1-ECP:OPS-RB-01`
- `W2-READ:W2-AUTH-01`

## 真值

- B1-MP：`CANDIDATE_NOT_ADOPTED`
- A5／A6：`NOT_SIGNED`
- B1 施工准入：`NOT_ADMITTED`
- 本對帳：`COUNTS_CORRECTED_NOT_ADOPTED`
