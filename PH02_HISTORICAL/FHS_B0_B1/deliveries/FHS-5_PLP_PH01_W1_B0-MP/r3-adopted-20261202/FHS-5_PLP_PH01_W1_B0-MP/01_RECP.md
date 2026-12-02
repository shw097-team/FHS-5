# 01｜RECP — 受界施工與接受合同（r3）

`FHS5-PLP/PH01/W1/B0` · `r3-adopted-20261202` · authority `OWNER-AUTH-20261202-01`

## 1｜共同邊界

- 唯一施工與產物根：`C:\Projects\Agent_Workspace\FHS-5_Workspace`；S 唯讀。
- 只寫 `R\B0_WORK\<run_id>`、`R\deliveries\...`；canonical／Oracle／fixture 唯讀。
- 每 operation 同入口、同 candidate、同 Oracle、同 scope；NEG 單變量；PC10 同根因 ≤2。
- 不建第二 Runtime／Registry／Reader；沿用 r2 的 Python 3.11、stdlib、既有 B0 impl／check。
- `FIN_ORDER=DENY`；未具權不執行 protected effect。

## 2｜功能角色與接受順序

| 角色 | 本輪配置 | 必要產物 |
|---|---|---|
| Human Owner | 單一 Owner；`OWNER-AUTH-20261202-01` | 接受同一凍結候選、範圍與限制 |
| Case Owner | 功能角色；讀原 expected 與 raw | `CASE_OWNER_REVIEW.json` |
| Checker | 分離 process＋獨立 assertion；非 producer 自簽 | `checker_receipt.json` 28 項 |
| Fresh Consumer | 新 process；真 parse／use／readback | `consumer_receipt.json` |
| Publisher | 合法 Git 認證；只推 branch | `PUBLISH_RECORD.json` |

Checker／Consumer 不宣稱 distinct human principal；接受收據明示 `functional / process-separated`。

## 3｜B0 實際入口

| 步驟 | 入口 | 輸入 | 輸出 |
|---|---|---|---|
| payload 驗證 | `B0/check/b0_b1_readback.py read` | r6 payload、exact pin、Z1／Z2 | `b1_readback.json` |
| 四 API | `B0/impl/b0_g3_bridge.py` | Z1 `f00b4…` | inspect／explain／render／compare raw |
| Pack identity | `B0/impl/b0_g3_consumer.py` / `inspect_package` | Z1 05、26 assets | per-asset hashes |
| Host consume | `B0/check/b0_served_consumer.py` | r6 c6 served `5a0c…` | fresh readback |
| OFF／ON | `B0/check/b0_off_on.py` | Z1 pin、scope `W1-NF-01` | `off_on.json` |
| W2 READ | `B0/impl/b0_case_consumer.py w2-read` | Z2 `7bdc…`、`W2-NF-01` | `w2_read.json` |
| 安全 | `b0_security_probe`（本輪新增 evidence tool） | payload／Z1 | `security_probe.json` |
| Checker | `b0_checker`（本輪新增 evidence tool） | 上述 raw | 28 項 receipt |

新增的 `b0_security_probe`／`b0_checker` 只作 evidence tool，不改產品 ABI、不改 68-member payload。

## 4｜WriteSet 與安全

| 動作 | 允許寫入 |
|---|---|
| read／inspect | `[]` |
| 產品 execute | `R\B0_WORK\<run_id>` |
| evidence／receipt | `R\deliveries\...\accepted-20261202T1000Z` |
| canonical／Oracle／fixture | 禁止 |
| W2 effect／S5／Release | 未授，禁止 |

安全控制：

- 受保護唯讀快照以 Windows `FILE_SHARE_READ` 持有，第二 writer 被 OS 拒絕；關閉後可寫，證明不是文件口號。
- ACL deny ACE 在本 sandbox 被靜默忽略（已實測後復原），故**不宣 ACL principal 隔離**；以 share-mode exclusion ＋ path confinement ＋ strict JSON ＋ heading-only ＋ untrusted-data 探針替代，並如實記錄。
- secret 只用 synthetic canary；不讀真憑證；憑證不落 R／log／commit。

## 5｜五維接受

| 維度 | 本輪成立條件 | 證據 |
|---|---|---|
| Outcome | C1–C5 真輸出且 fresh consumer 使用 | consumer receipt、r2 Q1–Q5 |
| Requirements | adopted active C1–C8；PH02 不清零 | 00 §2–3、RVI／PH02 ledger |
| Implementation | callable、span、三 identity、parity／rollback | checker 28 項 |
| Governance | scope、authority、no-forbidden、UNKNOWN recovery | Owner authority、security probe、receipt |
| Evidence | 四前／後生、same candidate、raw、C/H、LastGood | 本目錄＋r6 payload |

## 6｜接受與停止

- 全部 28 項 checker 與 Case Owner 三 realization 核證成立，才簽 `B0_ACCEPTANCE_RECEIPT.json` 的 `ACCEPTED`。
- 任一必要 predicate 失敗、Oracle 被改、secret 外洩、ACL 被冒宣、或 PH02 回流 active set，立即停止並記 FirstFail／Owner／Resume。
- 接受後不動 r6 歷史 bytes；新版只加 acceptance／C/H／seal。
