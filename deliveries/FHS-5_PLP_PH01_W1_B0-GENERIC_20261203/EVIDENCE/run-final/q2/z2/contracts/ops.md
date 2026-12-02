# OPS ECP Contract

- subject_id: `FHS-5_PLP/W2`
- scope: `W2-NF-01`
- profile: `GENERIC_CODEX_NATIVE_FIRST`
- manifest_sha256: `7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0`
- source_set_sha256: `baba9dd3b36fa6be47545220e71d7f1cbd9ff4abd5b85191d79c714f3c1c021f`
- manifest_identity_sha256: `e47e825e99ffec07496f570523eeed0f856f75349e6815c81e47fb28b8449134`

<!-- source: 02_W2_OPS_ECP.md:1-8 sha256=1ac6f6e014f85027fa58a9cbb2bfaf27bbfbeda0f1d85b7758d60e024eb094fa -->
# 02_W2_OPS_ECP｜G3 OPS-O01..06／WorldRaw／補償

| 欄 | 值 |
|---|---|
| candidate | `W2-G3-PCNF-r2` |
| status | `PACK_PRIMARY_AUTHORIZED_FOR_SCOPED_CONSTRUCTION`；OPS protected `NOT_ADMITTED` |
| basis | B4 §4.5.3、S1/W2/02、M2 §08、N09 §08、G24 |

<!-- source: 02_W2_OPS_ECP.md:9-19 sha256=39e197f066081abca1f1c21521859d43236a710b40e055227b79282f6bbdb680 -->
## G3-0 OPS-O01..06

| 原 op | 真操作／契約 | post／NEG／recovery |
|---|---|---|
| `OPS-O01` Host/Receiver probe | current HostID／principal／epoch／policy／ACL／output root、receiver actual signature／scope、tool version、prior prestate | 真 host／entry／IO ABI；skill／help 不等 serviced；unknown stop affected |
| `OPS-O02` Target/Preimage/Authority | exact WO／target-set／expected post＋live pre WorldRaw／existence／hash／ownership／allowed root＋exact grant／recovery | wrong principal／epoch／scope／expired／revoked／no prestate 早拒；request≠grant |
| `OPS-O03` Actual Receipt-Producing Work | actual fixed receiver（D04 repaired or verified existing）→normal authorized `receive`→real material／receipt；unique run output root | `w2_binding_receipt.json`＋`w2_effect_material/`＋world pre/post 真 bytes；atomic temp→replace（scope 允許）；actual argv／cwd／exit／raw；O03 不先 compensate |
| `OPS-O04` Compare WorldRaw/Semantic/Consumed | 分立 reader 重算 post、真 receiver／consumer parsed／use／readback／field equivalence；same Host/Epoch | exit0/post 錯 FAIL；exit anomaly with correct state separately；UNKNOWN 不盲 retry；先觀測 post 再還原 |
| `OPS-O05` Restore/Compensate | authorized host-specific restore／delete-created-only；核 preimage／post ownership／hash；actual argv／exit／raw→pre readback | restore original bytes／absence／ownership；outside unchanged；GIT_REVERT／RESET reject；未知 target 不刪 |
| `OPS-O06` UNKNOWN/Reconcile/OFF/Clean receive | 真 worker containment／termination、4 observed scenarios、world classification；OFF true positive controls／fresh relocated receive | TO_BEFORE only safe new attempt；TO_AFTER reconcile／compensate；MIXED/UNKNOWN stop；單 PID kill／log 刪／mock 不冒真 |

<!-- source: 02_W2_OPS_ECP.md:20-31 sha256=19e54b9fdede8667dbc68f04a7c2a8771cbb7a8fa827c393aeacb4b361e4f474 -->
## G3-1 七觀測

1. HostID／principal／epoch。
2. pre WorldRaw SHA。
3. atomic effect argv／actual exit。
4. post WorldRaw SHA。
5. receiver parse／use／readback。
6. compensation argv／kind。
7. pre-state restore readback。

Expected `OPS_VERIFIED`／`RECOVERED_PRE_STATE`（以原 exact frozen oracle 核）；forbidden `GIT_REVERT_USED`／`EXIT0_ONLY`／`NONEMPTY_PASS`。`verify_delivery` pure read preflight 不算 effect；`consume_verified` 不跳過 admission。

<!-- source: 02_W2_OPS_ECP.md:32-35 sha256=332124aa5ea009ed930141d8c0fb0fff026d2f0534ef73a71ce57a18e9da03e2 -->
## G3-2 順序與 UNKNOWN

`OPS-O03` 必須在 `O04` true post readback 前；`O05` restore 必須在 `O04` 後；不得先還原才驗世界。timeout／crash／partial：保存 op key／prestate／worker／argv／time／error／recovery；contain／terminate；WorldRaw 判 TO_BEFORE／TO_AFTER／MIXED／UNKNOWN；TO_BEFORE 只真隔離＋policy 允許新 attempt；TO_AFTER 核銷或具權補償；MIXED/UNKNOWN STOP_SCOPED。

<!-- source: 02_W2_OPS_ECP.md:36-50 sha256=ae82d0666d5a938602c024cd2313e1efe45b92169bd63a7a711796bd93343ba9 -->
## G3-3 CP-D

- CP-D11：`-01` terminated、`-02/-03` 舊 scope、`-04` pending；G13 finding 停 affected decision。
- CP-D12：B10 reader PRE；actual readback POST；B11 Checker 後驗；B12 Publisher release。
- CP-D08：O04 post 不作 pre；Evidence 後封。
- CP-D10：receiver 修補不刪現行 test；取歷史或新 instance。

來源：S1/W2/02、M2 §08、B4 §4.5.3、G24。證據見 [E01](../../02_EVIDENCE/E01_來源原義_跨包差額與證據.md)、[E02](../../02_EVIDENCE/E02_編包取證_驗收_交接.md)。

---

> **整合宣告**：本檔是當期唯一規範正文。下列 0A–0D 為原 S1 受影條款之整併，不再引用外部 S1 正文；其後為原 NF 正文。原 ID／Child／NEG／Exception／Case／Profile／HOLD／CR 全數保留，歷史 bytes 以 E01 §1 的 exact pin ／ locator 保存，不作並行主用。

---

<!-- source: 02_W2_OPS_ECP.md:51-54 sha256=70c8d9fa91f3e67f20b09fee7931e5653d01c6853b595e6cb92fec1a797ea8cb -->
## 0A｜OPS ECP 的受影增量（已整併）

原 `OPS-O01..O06` 全保留；本節只加 S3 的 OPS-A 具體入口與安全邊界。

<!-- source: 02_W2_OPS_ECP.md:55-65 sha256=fb2eb9bcf675d047e2b9861361ba2ed7ae2a73c0bc9acba966850a6a476d985f -->
### 0A.1 Host／principal／receiver（當期必填）

| 欄 | 要求 | 本輪 |
|---|---|---|
| HostID | 真 Host/session；不記私人原名 | `UNBOUND` |
| principal | 真 OS principal；與 DEV 分域 | `UNBOUND` |
| policy epoch | 真 policy snapshot；未宣告記 `NOT_DECLARED_BY_HOST`＋probe raw | `UNBOUND` |
| receiver ABI | `w2_receiver.receive()` 入口；`verify_delivery→consume_verified→receipt`；真 parse/use | `UNBOUND`（程式可定位） |
| target/output root | 授權、可逆、preimage/absence | `UNBOUND` |
| recovery | host-specific compensation／restore；非 git revert | `UNBOUND` |

<!-- source: 02_W2_OPS_ECP.md:66-73 sha256=37a93d743188b143750cee0d1627446bac00a1d28a95b29b15f77695afac56d1 -->
### 0A.2 OPS-A 最小切片

1. **O01/O02**：真 host/principal/epoch/ACL／target preimage／admission；未具權不 effect。
2. **O03**：在受權可逆 target 執行 atomic output/receiver effect；真 `receive()` 完整 verify→consume→receipt；不得自行填 `accepted/parsed=true`。
3. **O04**：獨立 post WorldRaw；檢查 output semantic、target/host/policy identity、原 acceptance；exit 0 但 post 不符 → `EFFECT_NOT_VERIFIED`。
4. **O05**：host-specific compensation 或原採納 restore；讀回 pre-state；不得用 git revert。
5. **O06**：timeout/partial/UNKNOWN → 先 readback/reconcile；不盲 retry；worker 未結束不解除隔離。

<!-- source: 02_W2_OPS_ECP.md:74-84 sha256=eb420a14ab313beb0f66fc97ea042a976a323c00a01b314f8d66915fca40d858 -->
### 0A.3 安全負例

| 輸入 | 期望 |
|---|---|
| 錯 principal／domain | `PRINCIPAL_DOMAIN_MISMATCH`；0 effect |
| 過期／撤權 scope | `NOT_ADMITTED`；0 effect |
| 錯 target／preimage drift | `TARGET_MISMATCH`／`PREIMAGE_DRIFT`；0 effect |
| 假 receiver receipt／只 hash | `CONSUMER_UNVERIFIED` |
| `git revert` 當 OPS recovery | `RECOVERY_KIND_MISMATCH` |
| UNKNOWN 盲 retry | `UNKNOWN_RETRY_DENIED` |

<!-- source: 02_W2_OPS_ECP.md:85-94 sha256=31df95b6ea7aed1ce74422fe83b31cb232ebb251b1c570ceddd6f801f2003042 -->
### 0A.4 不宣稱

`OPS_EXECUTED=NO`、`WORLD_EFFECT=NOT_RUN`、`W2-OPS-01=NOT_RUN`；不得以 W1 Host 證據抵 W2。

---

---

> 以下為整併後之當期正文（原 NF 全文；僅移除競爭主用與歷史前言，規範內容不減）。

<!-- source: 02_W2_OPS_ECP.md:95-96 sha256=43e863c63dbf0d9ac2e880d46dddd9bdbc4fba5f5e821e8976f929eaf0646436 -->
## 0｜OPS 域邊界

<!-- source: 02_W2_OPS_ECP.md:97-106 sha256=e0d4c748073d930d34e98eea22cf085f4a4707f5e4c8941b7918776c563914ca -->
### 0.1 適用與不適用

| 項 | OPS 域 | 不屬於 OPS |
|---|---|---|
| 身分 | HostID／OS principal／policy epoch／receiver ABI／output root／target kind | RepoRoot／HEAD／DEV write set（除非同 op 明確含 DEV，仍分欄） |
| 主要 effect | host state、受權 output、process/config 的原子可逆效果 | 只讀摘要、只列檔名、`git diff` |
| 回復 | host-specific compensation／restore／delete-created-only | `git revert`、`git reset`、全 repo rollback |
| 讀回 | 同 Host/Epoch 的 WorldRaw、receiver receipt、consumer parse/use | CLI stdout、exit 0、maker summary |
| 授權 | Owner/issuer 的 OPS scope＋Host/OS ACL＋receiver＋target＋expiry | 以 DEV scope、本機帳號或 W0/W1 舊授權自動取得 |

<!-- source: 02_W2_OPS_ECP.md:107-117 sha256=0fb8b39db761cf927dc1d403a2c7989fd617bfd490900e99181cce1c37efa065 -->
### 0.2 禁止事項

1. 不以 `git revert` 或任何 DEV reverse 作 OPS recovery。
2. 不以 `exit 0`、`CLI 0`、空 stdout、非空 dict 當世界已達。
3. 不把 W1 的 Host ledger／session／principal 帶入 W2。
4. 不在無 pre-state、無 receiver、無 host-specific recovery 時覆寫 target。
5. 不為求綠改 oracle、改 policy、提權、繞 sandbox／ACL。
6. 不在正式系統做破壞性故障注入；controlled fixture 只在專屬可逆 scratch。
7. 不把 Publisher／Release 當一般 OPS 前件；也不在無 Owner 發布授權時 push／deploy。
8. 未知 effect 不默認 READ；未取得真 host preimage 不覆寫；未取得真 principal/epoch 不執行 OPS。

<!-- source: 02_W2_OPS_ECP.md:118-129 sha256=9720b31afbd61ff84b8f47e0e971f06131c2a4aa5b9d75d73770df28cd039aea -->
### 0.3 Principal 分離

| 維度 | DEV | OPS |
|---|---|---|
| 身分 | RepoRoot／HEAD／ACL／WriteSet | HostID／OS Principal／PolicyEpoch／Receiver |
| 主要風險 | 污染工作樹、破壞 preimage | 影響 live Host、無法補償 |
| 回復 | reverse patch／rollback commit | host-specific recovery／compensate |
| 讀回 | git diff／test raw／consumer | WorldRaw／Original Receiver |
| 本輪 | `NOT_ADMITTED` | `NOT_ADMITTED` |

同一 OS 帳號可依法兼任不同責任，但每一域的 ACL、policy、receiver、preimage 必須分別核；不得虛造「兩個帳號」來假裝分離，也不得用 DEV ACL 代替 Host policy。

<!-- source: 02_W2_OPS_ECP.md:130-143 sha256=e984ea9a71a46ab8d05206d89280be1133dd4c24c873aa87616fa4c28ab561d9 -->
## 1｜每個 OPS op 的共同契約

| 區塊 | 必要欄 | 取得／驗證 | 拒收例 |
|---|---|---|---|
| identity | project/subject/scope/wave/batch/work/op_id、kind=OPS、candidate、pins、Req/Child/WP/Case | 同版 00/05 | W1 identity 當 W2；op id 重用 |
| authority | Owner/issuer decision、scope、allowed output root、target、expiry/revocation、Host/OS ACL、receiver ABI、原域 applicable ref | Owner＋Host/OS probe | `permission=true`、DEV scope、過期、越 target |
| host pre | host_id/session/OS/version、principal/ACL、policy/epoch、receiver、target path/kind/existence/bytes/hash、process state（如適用）、world reader、lastgood | 真 Host Reader／WorldReader | 無 epoch 造值、借 W1 Host、無 preimage 覆寫 |
| actual op | exact argv/cwd/env allowlist/timeout、receiver input/output contract、atomic temp→replace 或原生受權 effect、必要 process capture | actual help/entry；真 receiver | 猜 CLI、無 timeout、network/deploy/secret 未授權 |
| post/readback | receiver receipt、WorldRaw pre/post bytes/digest、semantic expected checks、same host/epoch/scope/subject、consumer parse/use | 獨立 reader／consumer | exit 0 當世界、只 list/hash |
| compensation | host-specific restore/undo/delete-created-only；pre absent 只刪本 op 創建且 hash/ownership match；不跟隨 link；recovery argv/digest；pre-state readback | 另存 evidence root | `git revert`、強刪、刪他人 |
| unknown | timeout/partial/exit0 mismatch/policy changed → readback by original/native reader；proven outcome 才 decide；stop/reason/lastgood/next/resume | WorldReader/reconcile | 盲重試、retry 代 compensation |
| idempotency | host＋op＋epoch＋work order＋preimage 的 stable key；同 key 先讀回 | 本地 ledger | 無 key 重放 |
| actual | 本輪 `null` | 真跑才填 | 預填 observed |

<!-- source: 02_W2_OPS_ECP.md:144-160 sha256=9ac9c0fce6ff6bb0a76f049eb8c005ed11099e7fa527b210d1d79268da556412 -->
## 2｜O01 Host / Receiver Probe

| 欄 | 內容 |
|---|---|
| identity | `op_id=OPS-O01`；work=`W2-NF-O01-<run>`；effect=`HOST_READ`（非 effect） |
| Req/Child/WP/Case | W2-B03、W2-NF-C、U-014.a/b/c、WM2-P02、W2-DEV-02 對照 |
| authority | Host READ scope；Owner ref＝`null`；Host ACL＝`null` |
| host pre | 無（只 probe）；不得改 state |
| target | 無 write |
| procedure | 真 Host/session/OS/version/principal/policy/receiver/entrypoint/help probe；見 §2.1 |
| expected | host_id/principal/epoch/receiver 各可取得或明示 `UNBOUND`；entrypoint 可用；版本/argv 可核 |
| readback | 同 probe 重讀；值一致 |
| compensation | N/A；刪本 op 暫存 |
| unknown | `HOST_UNKNOWN` → 停 OPS |
| stop/resume | 無真 Host／receiver → `W2_HOST_BIND`；真值到才 resume |
| actual | `null` |

<!-- source: 02_W2_OPS_ECP.md:161-175 sha256=874d9ddf209fc96ebf3a8fdf5ceca7beb21c9dc55d1457f4f99e94483cbffdc6 -->
### 2.1 Probe 命令（placeholder 須先解析）

```powershell
Get-Command codex, python, git
codex --version
codex --help
python --version
whoami
$env:COMPUTERNAME
Get-ExecutionPolicy -Scope Process
icacls <allowed_output_root>
```

不得把作者主機的 `CodexSandboxUsers`、`C:\Users\user` 或 W1 session 當 W2 Host/principal。若真實 Host 是 container/cloud/其他 OS，必須改用該 Host 的 reader/entrypoint；本契約的 Windows 命令只是一種可取得路徑，不是 universal。

<!-- source: 02_W2_OPS_ECP.md:176-179 sha256=d15c2a71e90f4da2576490d8dd44527766da8a8c0cbc3db339afcafde97ed8a3 -->
### 2.2 輸出

`HostBindingCandidate`：`host_id_ref, session_ref, os, version, principal_ref, acl_ref, policy_epoch, receiver_abi, entrypoint, observed_at`。本輪全 `null`。

<!-- source: 02_W2_OPS_ECP.md:180-196 sha256=249c9d974385d665ffc1c6f6354885f4f828b3dc8da9b2ce46356f3cd24726f3 -->
## 3｜O02 Exact Target / Host Preimage / Authority

| 欄 | 內容 |
|---|---|
| identity | `op_id=OPS-O02`；work=`W2-NF-O02-<run>`；pre-state |
| Req/Child/WP/Case | W2-B03/B08/B09/NF-C、U-014.a/b/c、W2-AUTH-01、W2-OPS-01 |
| authority | OPS scope＋Host/OS ACL＋allowed output root＋target；Owner ref＝`null` |
| host pre | O01 binding；逐 target existence/kind/bytes/SHA；absent 需 parent probe；output root 可寫性 |
| write set | 空（只 freeze）；不得先寫再驗 |
| procedure | target raw hash／existence／ownership；WorldReader pre snapshot；lastgood；receiver schema/version；admission 對位 |
| expected | exact target set、preimage/absence receipt、WorldRaw pre、receiver contract、admission/scope/target 一致 |
| readback | 第二 reader 重讀 preimage/WorldRaw |
| compensation | N/A |
| unknown | `HOST_UNKNOWN`／`WORLD_UNKNOWN` → 停 O03 |
| stop/resume | 無 pre-state／越 target／principal mismatch → 停；真 receipt 到才 resume |
| actual | `null` |

<!-- source: 02_W2_OPS_ECP.md:197-206 sha256=28fd00ef1155cc9dbad37ebcbfefe1edbb30fdb7ada5b52ad892b348b7af4a86 -->
### 3.1 Admission 檢查（不是 Grant 生成）

| 檢查 | Expected | 反例 |
|---|---|---|
| Owner/issuer ref | 同 subject/scope、未過期、未撤銷 | `permission=true`、作者 ECP |
| scope/target | exact target 在 allowed root 內 | 超 scope、symlink 逃逸 |
| principal/epoch | 同 Host/OS domain | DEV principal、W1 epoch |
| preimage/absence | 真 receipt | 空 SHA、舊 bytes |
| receiver | 真 ABI/schema/version | 無 receiver 或猜 schema |

<!-- source: 02_W2_OPS_ECP.md:207-224 sha256=b5ed29eaecfc4f577a465654d534be7f81120b89be3190281b40c0d9e3ab3370 -->
## 4｜O03 Actual Receipt-Producing Work（OPS-A）

| 欄 | 內容 |
|---|---|
| identity | `op_id=OPS-O03`；work=`W2-NF-O03-<run>`；kind=OPS；effect=`HOST_EFFECT`（受權原子 output/receiver effect） |
| Req/Child/WP/Case | W2-CODEX-02、W2-B03/B08/B09/B13/NF-B/NF-C、U-014、WM2-P05、W2-OPS-01、N05/N06 |
| authority | O02 通過的 Owner 授權、Host/OS ACL、allowed output root、exact target、receiver；`null` 則不得執行 |
| host pre | O02 preimage/WorldRaw/lastgood；output root 可寫；無他人檔案衝突 |
| target/write set | 只列 allowed output root 內的當期 W2 工作產物/receipt；不得刪歷史交付；若 pre absent，只建立本 op 新檔 |
| procedure | ① 建 unique run dir（含 op/epoch/time/random）；② 以修正後 receiver 或 Native direct consumer 產生當期 W2 binding/effect receipt/material；③ atomic `temp→replace`；④ capture argv/cwd/exit/stdout/stderr/tool version；⑤ 立即 post readback |
| expected | 真 target bytes/absence post；receiver receipt 可 parse；semantic fields 與 expected 一致；consumer 真 use；same Host/Epoch |
| readback | 不同程序讀 receiver receipt／WorldRaw；重算 SHA；consumer parse/use |
| compensation | 見 O05；host-specific restore 或 delete-created-only；不 `git revert` |
| idempotency | `(host_id, op, epoch, work_order, preimage)`；同 key 先讀回，不重派 |
| unknown | timeout/partial/exit0-wrong-post → O06；不得直接重跑 |
| stop/resume | 無授權／receiver／preimage／recovery → 停；真 receipt 到才 resume |
| actual | `null` |

<!-- source: 02_W2_OPS_ECP.md:225-237 sha256=ef500ad3a518cbfdc412d3a8655086c4c7304db0b55763384cfdf3f67425d06f -->
### 4.1 OPS-A 最小合法 slice

1. 在 Owner 授權的**隔離 output root**（不是 Downloads、不是 W1 sealed root）建立唯一 run dir。
2. 用 **`R2` receiver**（＝ `01` DEV-D04 產出的已修正 receiver；若 Owner 不允許改 W1，則為 `01` D02 選定並受權建成的 W2 thin wrapper —— 兩者都是受權 DEV op 的產物，不在此另造）對當期 W2 六檔/pins 做真 parse/use/readback，產出：
   - `w2_binding_receipt.json`（scope/host/epoch/pins/parsed summary）；
   - `w2_effect_material/`（必要的工作資料，如 source→Req→ECP→Case index）；
   - `world_pre.json`／`world_post.json`（target hashes/absence/consumer readback）。
3. 由**不同程序**讀回 receipt/material，重算 SHA，確認 semantic。
4. 在另一受權 evidence root 保存 raw。**O03 不自行補償**：移除／還原只由 O05 執行；O04 必須在 O05 之前讀到 post state，否則無效果可驗。
5. 若只做 READ、不產生受保護世界狀態，不得算 OPS-A；必須有真 pre/post/compensation。

**Why this is OPS, not DEV**：它在受權 Host/output 上改變檔案世界狀態，需 host pre/post、receiver、compensation 與 WorldReader；不是 repo patch。

<!-- source: 02_W2_OPS_ECP.md:238-243 sha256=16d9f7744e62ae3455b9077e6f953fdbd1303095d9d976b80c8025d72c1db48c -->
### 4.2 輸出 receipt 最小欄

`run_id, subject/scope, project/wave/batch/work/op, candidate_sha, source_manifest_sha256, pack_sha, host_id, principal_ref, policy_epoch/epoch_state, receiver_id/version, argv, cwd, timeout, exit, stdout_sha256, stderr_sha256, pre_world_sha256, post_world_sha256, receiver_receipt_sha256, semantic_expected, observed, verdict, first_fail, raw_ref, compensation_ref, consumer_id, consumer_readback_sha256, **checker_id, checker_receipt_sha256**`。

`checker_id` 與 `consumer_id` 必須是**兩個 distinct receipt**（`00` §0.2、`03` §0.1.7）；Maker 不得自簽 independent，OPS 的 maker 收據不因帶了 consumer readback 就成為 Checker verdict。

<!-- source: 02_W2_OPS_ECP.md:244-259 sha256=2204d024d5caf38f20aef927527c50ef5c32182cec93217db77fc352fba5661b -->
## 5｜O04 Compare WorldRaw / Semantic / Consumed

| 欄 | 內容 |
|---|---|
| identity | `op_id=OPS-O04`；work=`W2-NF-O04-<run>`；post compare |
| Req/Child/WP/Case | W2-CODEX-02/04、W2-OPS-01、N04/N06、J3-T01 |
| authority | READ evidence；不改 target |
| host pre | O03 post；same Host/Epoch/scope |
| procedure | 重算 pre/post WorldRaw；比 expected predicate；consumer parse/use；確認 `consumed=true` 由實際 parse 推導 |
| expected | post 世界符合 expected；consumer 真讀；不是 exit0／非空 dict |
| readback | 第二 reader 重算；raw locator 可移植 |
| compensation | 不在此 op 執行；失敗交 O05/O06 |
| unknown | exit0 但 post 不符 → `EFFECT_NOT_VERIFIED`；世界不可知 → `WORLD_UNKNOWN` |
| stop/resume | 語義不符 → 停 claim；必要 rollback/compensate；真 reader 到才 resume |
| actual | `null` |

<!-- source: 02_W2_OPS_ECP.md:260-270 sha256=16270aa4cae0d7a877cdd26eb8d52037989f66d54fd00e4a211dadfd7ad99082 -->
### 5.1 判定表

| 狀況 | Verdict | 動作 |
|---|---|---|
| exit 0＋post expected＋consumer consumed | `VERIFIED` | 可進 O05（若需 restore）／P06 |
| exit 0＋post 不符 | `EFFECT_NOT_VERIFIED` | 不升 PASS；補償／最小修補 |
| exit≠0＋post 已達 | `VERIFIED_WITH_EXIT_ANOMALY` | 讀回確認，不重跑 |
| exit≠0＋post 未達 | `FAILED_PRE` | 可依法一次 retry 或 stop |
| partial | `PARTIAL` | 限定補償或 stop |
| 世界不可知 | `UNKNOWN` | O06 readback/reconcile |

<!-- source: 02_W2_OPS_ECP.md:271-287 sha256=4cd15f9a8cc5d68ccb258ba70ef479b4712053cdd62b5a0a067f652ea79b4b6a -->
## 6｜O05 Restore / Compensate / Verify Pre-State

| 欄 | 內容 |
|---|---|
| identity | `op_id=OPS-O05`；work=`W2-NF-O05-<run>`；compensation |
| Req/Child/WP/Case | W2-B13、U-014.d、WM2-P06、W2-OPS-01/02、J3-T02 |
| authority | 受權 recovery root；只碰本 op target |
| host pre | O03/O04 post；preimage/absence；ownership/hash 可核；他人檔案不碰 |
| write set | host-specific restore／undo／delete-created-only；不跟隨 link |
| procedure | ① 讀 pre-state；② 若 pre 存在，restore 原 bytes/ownership（合法且可逆）；③ 若 pre absent，只刪本 op 創建且 hash/ownership match 的 target；④ capture argv/exit/raw；⑤ 讀回 pre-state |
| expected | target 回到 preimage/absence；unrelated 檔不變；WorldRaw 回到 pre；consumer 讀回 |
| readback | 同 Host/Epoch WorldReader；逐檔 hash；ownership |
| compensation | 若補償失敗 → `W2_RECOVERY`；保 LastGood/raw；回 Owner，不強刪 |
| unknown | 無法判定 ownership/hash → 停；不刪 |
| stop/resume | 無 preimage／未知 target → 停；真 recovery 能力到才 resume |
| actual | `null` |

<!-- source: 02_W2_OPS_ECP.md:288-291 sha256=855eb4b6bb191a2196e7381dcb4eff58e7535af34cc0584ebf85db3752c7a03e -->
### 6.1 `RECOVERY_KIND_MISMATCH`

`git revert`、`git reset`、DEV reverse、全 repo rollback 都不是 OPS compensation。若把它們送進 OPS recovery，必須早拒、zero host effect、記 `RECOVERY_KIND_MISMATCH`；不得先用它們改世界再說「已恢復」。

<!-- source: 02_W2_OPS_ECP.md:292-307 sha256=16e9fb10f0163cb1b566e344be0b4f16ee13a363f2f87c0155768d5fea6b646c -->
## 7｜O06 UNKNOWN / Reconcile / OFF / Clean Receive

| 欄 | 內容 |
|---|---|
| identity | `op_id=OPS-O06`；work=`W2-NF-O06-<run>`；reconcile |
| Req/Child/WP/Case | W2-CODEX-04、W2-B10/B13、N06/N10/N11、J3-T02/T05 |
| authority | READ/reconcile；effect 只在授權且 idempotent 時 |
| host pre | O03–O05 raw；lastgood；policy epoch |
| procedure | ① 以原/native reader 重讀世界；② 分類 timeout-before／timeout-after／partial／exit0-wrong-post；③ 確證 post 已達→驗證；仍 pre→必要一次 retry；partial→補償/stop；④ OFF/clean receive 用隔離 root＋正控 |
| expected | 四類 observed 分帳；不盲重試；OFF 雙方真成功＋正控；clean receive 早拒錯 pin |
| readback | 第二 reader；raw/exit/argv |
| compensation | 依分類；失敗回 Owner |
| unknown | 不得以 retry 代替 reconcile；`UNKNOWN_RETRY_DENIED` |
| stop/resume | 世界不可知 → 停受影 op；真 reader/policy 到才 resume |
| actual | `null` |

<!-- source: 02_W2_OPS_ECP.md:308-318 sha256=ed8cb53c2c30ab7e7bffec050a48ec9e9819c64995297507d105d5c76a770e01 -->
### 7.1 四類 controlled fixture（隔離、可逆、不得碰正式系統）

| Fixture | 注入 | 必要 observed | 允許決策 |
|---|---|---|---|
| F-TO-BEFORE | 寫入前 timeout | pre 世界不變；無 partial | 可一次有理由 retry（若權限有效/idempotent） |
| F-TO-AFTER | 寫入後失去 response | post 已達但無 receipt | 先 readback；確證後驗證，不重複 |
| F-PARTIAL | 部分輸出 | partial target set；hash 可核 | 限定補償或 stop；不得重跑全量 |
| F-EXIT0-WRONG | exit 0 但 post 不符 | exit/raw/post 三者不一致 | `EFFECT_NOT_VERIFIED`；不升 PASS |

每一 fixture 必須有 runner 造成的真狀態、raw、readback；只傳 enum 不算。F-PARTIAL 可與 `W2-OPS-01` 的 scratch 子例共享，但每個 child 要獨立 observed。

<!-- source: 02_W2_OPS_ECP.md:319-325 sha256=c8dfd43a53d1757c128aaafeb6c99e15eaa18c15c9c01e65b5e4607f8ffc9cc3 -->
### 7.2 OFF / clean receive

1. **同一 W2 合法任務**：ON 用 applicable TPM/Guide/Bridge；OFF Native direct 不 import optional products/Legacy；隔離 ON/OFF roots。
2. **PASS 合取**：雙方 exit/semantic 真成功；同 stable full applicable projection；blocker/positive control 成立；forbidden imports/calls=0；同 preimage/recovery/無越界。
3. **空 env flag 不算**；需真 import/call block／absent probe＋positive control；negative double-failure。
4. **Clean receive**：乾淨隔離 snapshot、exact pins、case IDs/semantic/raw；錯 pin 早拒＋真 material consume；不再讀原 workspace。

<!-- source: 02_W2_OPS_ECP.md:326-341 sha256=6cb5d2b258e599782808d8e72db4db02b9621b3b9df53165a15012126dcc3115 -->
## 8｜Late-bind 與 stop/resume

| 欄 | Producer | 取得 | Consumer | 必要時點 | FirstFail | Resume |
|---|---|---|---|---|---|---|
| host_id | Host Reader | 真 Host/session probe | O01/O02 | OPS pre | `W2_HOST_BIND` | 同 Host readback |
| principal | OS Reader | `whoami`/token/ACL | O02 | OPS pre | `PRINCIPAL_DOMAIN_MISMATCH` | 真 principal |
| policy epoch／`epoch_state` | Host/Policy Reader | policy snapshot/version；host 未宣告時記 `epoch_state=NOT_DECLARED_BY_HOST` ＋ probe 原始輸出（事實記錄，非造值） | O02 | OPS pre | `W2_HOST_BIND`（僅 probe 不可執行時） | 真 epoch 或合法 `NOT_DECLARED_BY_HOST` |
| receiver | Host/Receiver Owner | entrypoint/help/schema | O03 | effect pre | `CONSUMER_UNVERIFIED` | 真 receiver |
| target/preimage | WorldReader | 逐 target existence/bytes/SHA | O02 | effect pre | `WRITE_SET_UNBOUND` | 真 preimage |
| output root | Owner/Host Owner | allowed root＋ACL | O03 | effect pre | `NOT_ADMITTED` | 真授權 |
| recovery | Host Owner | host-specific argv/dry check | O05 | 可恢復能力 pre | `W2_RECOVERY` | 真 recovery |
| WorldRaw | WorldReader | same Host/Epoch raw | O04/O05 | post | `EFFECT_NOT_VERIFIED` | 真 reader |
| admission | Owner/issuer | decision/work order/ACL | O02 | effect pre | `W2_ADMISSION` | 同 scope receipt |

**Stop scope**：缺 Host/principal/epoch → 停 OPS，不阻 DEV 設計；缺 receiver/recovery → 停受影 effect，不阻其他合法 op；缺 WorldReader → 停 claim，不把 exit 0 當結果。

<!-- source: 02_W2_OPS_ECP.md:342-343 sha256=e8639a2c75136427ce638d696f4cbbbfcc963ad79ff0bc49f94d0e9d14d7c9ea -->
## 9｜OPS op 完成與 Claim

<!-- source: 02_W2_OPS_ECP.md:344-352 sha256=fb5c89ba363c1bfb0b4a886b670f2ba4e7e927d39987f94f010dbe6af7c3499c -->
### 9.1 完成條件

1. O02 admission/ACL/principal/epoch/target/preimage 真成立。
2. O03 真改變受權世界狀態，atomic，有 argv/exit/raw。
3. O04 post WorldRaw 與 semantics 真 observed；consumer 真 consume。
4. O05 host-specific compensation 真執行、pre-state 讀回；不是 `git revert`。
5. O06 若有 UNKNOWN，四類有真 readback；不盲重試。
6. 所有 raw 綁 subject/scope/host/epoch/candidate/receiver。

<!-- source: 02_W2_OPS_ECP.md:353-364 sha256=e5cce1c727706982d1158a8c23cdce54936089ed358e21d82f3cb3f69fbe6739 -->
### 9.2 本輪 claim

| 項 | 值 |
|---|---|
| OPS 契約 | `PLANNED` |
| Host/Receiver | `null`／`W2_HOST_BIND` |
| Admission | `NOT_ADMITTED` |
| 實際 host effect | `0`（作者回合） |
| Actual raw | `null` |
| 可宣 | 契約可施工、compensation/UNKNOWN 路徑具名 |
| 不可宣 | `W2-OPS-01` PASS、任何 host effect、任何 W2 施工完成 |

<!-- source: 02_W2_OPS_ECP.md:365-367 sha256=c0f8fcc070a9139097106dcc823a257025da109e67ca22df6b98e457f386e84e -->
### 9.3 最短 Next

Owner 採納並提供真 Host/principal/epoch（或合法 `NOT_DECLARED_BY_HOST`）/receiver（`R2`）/output root/preimage/recovery 後：`O01 → O02 → O03(OPS-A) → O04 → O05 → O06`。順序是**單向**的：O03 只產出效果、**不補償**；O04 讀 post 並判定；O05 才移除／還原並讀回 pre-state；O06 只在 UNKNOWN 時接手。O03 必須是真 receipt-producing work，不是只讀摘要。
