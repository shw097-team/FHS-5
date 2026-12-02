# DEV ECP Contract

- subject_id: `FHS-5_PLP/W1`
- scope: `W1-NF-01`
- profile: `GENERIC_CODEX_NATIVE_FIRST`
- manifest_sha256: `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc`
- source_set_sha256: `a176836bf54cd5ebcbed02d96fabd25d7e310f858db1fa5c221c36463e832428`
- manifest_identity_sha256: `976615d84cdb1da4ece22f9c8141493852dd9c8124b2f55fbf876e1d4481a6e2`

<!-- source: 01_W1_DEV_ECP.md:1-8 sha256=2dcbd36b3ce758043ddac6d372c66bb08b6973e4acdbeb121b8d5dcee1e34265 -->
# 01_W1_DEV_ECP｜G3 DEV38 逐義契約

| 欄 | 值 |
|---|---|
| candidate | `W1-G3-PCNF-r2` |
| status | `PACK_PRIMARY_AUTHORIZED_FOR_SCOPED_CONSTRUCTION`；DEV protected `NOT_ADMITTED` |
| basis | B4 §4.4.2、S1/W1/01、M1 §08、N08 §08、G18 |

<!-- source: 01_W1_DEV_ECP.md:9-20 sha256=b060d6cfcb20c7d8b980670a18adb0f0077805b1c9ae714ee8b29880120bc61e -->
## G3-0 D1–D7

| D | 受影操作／落點 | 退出／反證 |
|---|---|---|
| D1 Bootstrap | true RepoContext／ACL、source／pack／LastGood、actual code／entry、Python 3.11 原條款＋Git／CODEX version／isolated root | `DEV-APP/EFF/PRE/OP01/02/PERM`；unknown／invalid root 停 affected |
| D2 ABI/reader | `nf_reader.py`、`bridge_nf.py`（先核當期路徑）、00–05 strict parser、15 projection only | `DEV-WS02`；identity／ABI lossless、exact diff；不改原 reference parser |
| D3 product core | `tpm_contracts_nf.py`、`guide_nf.py`、`body_resolver.py`、`bridge_nf.py`、`abi_guard.py`；真 API／fixture POS/NEG | `DEV-WS01/03/ADP01–03/OP04`；Guide non-grant／Bridge no-write／full body |
| D4 Host/second pack | `host_facade.py`、`w1_consumer.py`／actual entry；two packs／Consumer | `DEV-WS04/ADP04/OP06`；no fake service／hash-only |
| D5 Freeze/test | 原 13×2 assets、Case Owner predicate／fixture／Oracle 前 freeze；unique run | `DEV-POST02/RB02/03`；source／fixture／Oracle pin exact |
| D6 Minimal repair | actual first_fail／ChangeCone；exact diff／preimage／reverse／LastGood；same-entry retest | `DEV-IDEM01–03/PROH04/RB04`；no blind retry |
| D7 Seal/handoff | 5 MD＋05；6 identity、postimage／raw join／guard／readback、true W2 consumer | `DEV-POST01..05/RB01..04`；old guard 不判新包、no overclaim |

<!-- source: 01_W1_DEV_ECP.md:21-24 sha256=ebcac795de8032e38e56bc012e7794f16642867aa71430ca9b472a2714bcc31a -->
## G3-1 38 DEV 原義

38 = `DEV-APP-01`、`DEV-EFF-01`、`DEV-PRE-01..05`、`DEV-WS-01..04`、`DEV-PROH-01..04`、`DEV-OP-01..06`、`DEV-ADP-01..04`、`DEV-POST-01..05`、`DEV-RB-01..04`、`DEV-IDEM-01..03`、`DEV-PERM-01`。每列原 statement／precondition／expected／NEG／source 必須從 G18 S1 `01_W1_DEV_ECP.md` L106–143 回取；本 G3 只給 grouping，不以摘要 freeze。

<!-- source: 01_W1_DEV_ECP.md:25-33 sha256=6f79b93ea8f5fd585734ccf00975400e9552f57c832513cc304ea1dbdf87bcc6 -->
## G3-2 實際邊界

- WriteSet 必現地逐 path／operation／preimage／absence／parent／expected／recovery；原 D/WS group 是 scope 候選，非 wildcard permission。
- 所有 source／old primary／frozen fixture／Oracle／Registry／LastGood readonly；新 fixture revision 需 Case Owner。
- DEV-PRE05 Python 3.11 不自動視 3.13+ 同義；版本差異需適配。
- `DEV-ADP-01` 真 `NONE_GRANTED`／no WorkOrder，不由 N03 delta 替代；`DEV-ADP-02` 真 no-write；`DEV-ADP-03` 6 類 NEG 不由 OFF trace 代；`DEV-POST/RB/IDEM` 需具體 readback／restore／noop。
- `--help`／unit policy 只證工具；D3 需 actual API output＋consumer。
- 無真授權只 lawful preflight；不提前做 W2 protected effect。

<!-- source: 01_W1_DEV_ECP.md:34-48 sha256=a37688bd4f8d8731c1a53d8e582454794b86a3697b7e3d6f78928dece8d7ae79 -->
## G3-3 CP-D

- CP-D07：67 原 statement／pre/post/NEG 不在 M1 摘要；38 逐列由 G18 原表派生。
- CP-D09：R HEAD G09 S1；G10 module 遠端／歷史候選；本地 signature 才 BIND。
- CP-D10：DEV01 ADD 若已存在，不刪現檔造 absence；取歷史 preimage 或新 instance。
- CP-D11：舊 grant 不復活；本輪只設計。

來源：S1/W1/01、M1 §08、B4 §4.4.2、G18／G12。證據見 [E01](../../02_EVIDENCE/E01_來源原義_跨包差額與證據.md)、[E02](../../02_EVIDENCE/E02_編包取證_驗收_交接.md)。

---

> **整合宣告**：本檔是當期唯一規範正文。下列 0A–0D 為原 S1 受影條款之整併，不再引用外部 S1 正文；其後為原 NF 正文。原 ID／Child／NEG／Exception／Case／Profile／HOLD／CR 全數保留，歷史 bytes 以 E01 §1 的 exact pin ／ locator 保存，不作並行主用。

---

<!-- source: 01_W1_DEV_ECP.md:49-52 sha256=95733396810b5d6ea5ebb1243cba8e7fa2a72955acedf4a1a977ef37b153ec3a -->
## 0A｜DEV ECP 的受影增量（已整併）

原 38 個 DEV ECP ID（`DEV-APP-01`…`DEV-PERM-01`）逐項保留；本節只加當期 repo 事實與 S2 的精確入口。

<!-- source: 01_W1_DEV_ECP.md:53-63 sha256=937f5f690ec933422b302bb8804f3b1943c279500a051dd6d98b642624dfa244 -->
### 0A.1 本輪真 repo 觀測

| Probe | 實際 | 判定 |
|---|---|---|
| `git -C C:\Projects\Agent_Workspace\FHS-5_Workspace rev-parse` | exit 128／`Permission denied` | `REPO_CHDIR_DENIED`；不得宣 live root |
| `git --git-dir=...\.git rev-parse HEAD` | `c2d8084ba24dd8df3fa62259bba496f4fb9caa85` | 只讀 metadata |
| 固定 W1 pack commit `9fae9257…` | `cat-file -t` = `commit`；5 MD＋05＋26 assets 可 `git show` | 來源血緣成立 |
| 本地 W1 六檔 vs Git blob | 6/6 bytes 全等 | `GIT_EQ` |

`repo_root/HEAD/ACL/preimage` 仍 `UNBOUND`。S2 的 P03 必須在 Owner 授權、可 chdir 的隔離 worktree 重做 `DEV-PRE-01`，不得以 `C:\Projects\...` 的 metadata 冒充產品 root。

<!-- source: 01_W1_DEV_ECP.md:64-75 sha256=5bb5f0b9c20c190ca463a689935a8c61ebb82b5bef5529a9de8e690c15c9c449 -->
### 0A.2 當期 write-set 邊界（S2）

| 類 | 允許 path（relative to authorized worktree） | 前置 |
|---|---|---|
| reader/ABI | `W1/impl/w1_nf_reader.py`、`W1/impl/body_resolver.py`、`W1/impl/bridge_nf.py` | 對應 preimage SHA 或 ABSENT |
| Guide | `W1/impl/guide_nf.py`＋render/negative tests | 四函式／九鍵 spec |
| Host/consumer | `W1/impl/host_facade.py`、`W1/impl/w1_consumer.py` | 真 host probe |
| tests | `W1/check/test_*.py` | frozen fixture/oracle |
| 禁止 | 原 W0/M/B/WM/W1M、舊 primary、`08_*`/`09_*` 歷史、任何 marker/ACL | 只讀 |

不得以全 repo glob 或 `git add -A` 代替 exact write-set；不得把 `git revert` 當 OPS restore。

<!-- source: 01_W1_DEV_ECP.md:76-86 sha256=d205331dd603d8a5e422262ffead7297fbdd9ab18565525778b26b05417c1491 -->
### 0A.3 正負例

| 類型 | 輸入 | 期望 |
|---|---|---|
| POS | 合法 root＋exact write-set＋preimage | patch、tests、post SHA、reverse 讀回 |
| NEG | 同名異 SHA／alias 推定 | `SOURCE_IDENTITY_HOLD` |
| NEG | write-set 外變更 | `WRITESET_VIOLATION` |
| NEG | 假 grant／`permit=true` | `FALSE_AUTHORITY`；0 write |
| NEG | heading-only／unknown drop | `ABI_LOSSY_CROSSWALK` |
| 正控 | spy 檢出一次合法 write | 正控 >0；負控 0 |

<!-- source: 01_W1_DEV_ECP.md:87-96 sha256=8a431ffb9ac5e6e288cc600437cfd73d4715b5f3eed4eb3b4e556823bcc85a7c -->
### 0A.4 不宣稱

`DEV_EXECUTED=NO`、`EFFECT_VERIFIED=NO`；38 列是原義映射，不是當期已跑。

---

---

> 以下為整併後之當期正文（原 NF 全文；僅移除競爭主用與歷史前言，規範內容不減）。

<!-- source: 01_W1_DEV_ECP.md:97-119 sha256=542dcb92fc4fbe6295879d5684960b4741c13a0381c400c750e858396d9ebd67 -->
## 1｜RepoContext 與本機真 probe（2026-11-25）

| 欄 | 實際值 | 證據 |
|---|---|---|
| 來源根 | `C:\Users\user\Downloads\FHS-5`（遞迴唯讀） | 本輪大量實讀；寫入未授權 |
| 既有工程 repo | `C:\Projects\Agent_Workspace\FHS-5_Workspace`（原樹未改） | `.git` 存在 |
| W1 實作 worktree | `C:\Projects\Agent_Workspace\FHS-5_W1_NF_r2` | `git worktree add` 自 `c2d8084…` 建立 |
| repo branch | `codex/w1-nf-r2-20261125`（worktree）；原樹仍 `codex/b0-nf-20261125` | `git status --branch` 實讀 |
| repo HEAD | `c2d8084ba24dd8df3fa62259bba496f4fb9caa85` | 兩樹同 base；與 PLAN 基線 main 同 commit |
| remote origin | `https://github.com/shw097-team/FHS-5.git` | `.git/config` 實讀 |
| dirty／untracked | worktree 起始 clean；本輪新增 `W1/impl/w1_nf_reader.py`、`W1/check/test_w1_nf_reader.py`、evidence raw（未 commit 前為 untracked）；原樹未動 | 不假 clean |
| repo 寫入 ACL | worktree **WRITE_OK**（本輪使用 `require_escalated` 真寫入；使用者明示授權）；原樹仍唯讀 | 產品 DEV 已實際開始 |
| 本輪可寫根 | outputs ＋ `C:\Projects\Agent_Workspace\FHS-5_W1_NF_r2`（worktree） | 兩者均實際可寫 |
| Python | `3.11.9` | `python --version` |
| Git | `2.53.0.windows.1` | `git --version` |
| CODEX CLI | `codex-cli 0.164.0`（`codex.ps1`）；`codex exec --help` 可讀 | `codex --version`／`exec --help`；只證非互動入口存在，不證 W1 plugin loaded |
| OpenSpec | `2.0.0`（`openspec.ps1`） | `openspec --version`；只證 CLI 存在 |
| 網路／GitHub | `ls-remote`／push 成功；remote branch `codex/w1-nf-r2-20261125` = `8d250c6c9d88d4c6d3c53117f396d39ab7a4596d`；main 未動（`c2d8084…`） | token 經暫存 credential store 使用；未輸出 |

**結論**：W1 產品施工入口已建立並真跑第一個合法操作（`inspect`）；`W1_EXECUTION_READY=READY` 的 root／ACL／entry／input 條件已具。最終 13 案／獨立 consumer／Host served/consumed 仍未跑，故 `W1_NF_VALIDATED` 仍 `NOT_CLAIMED`。

---

<!-- source: 01_W1_DEV_ECP.md:120-168 sha256=25a86e53ac05a3a80c958469634850bcc0fbb6296f98f48a9ad38f79457344c7 -->
## 2｜38 個原 DEV ECP ID：逐原義 Native 承接

> 讀法：`原義` 為舊 `03_DEV_ECP.md`／W1M §02.4B 的實質語義，不是標籤；`Native 承接` 是可直接施工的 operation；`Pre` 與 `Post` 為每操作最小證據。`D#` 指 §3 的建造步。任何列都不因 `PROFILE_ONLY` 而刪安全責任（D02）。

| ID | 原義 → Native 承接（operation／目標） | Pre（真前件） | Post／Readback | Recovery／NEG | 步 |
|---|---|---|---|---|---|
| `DEV-APP-01` | Applicability：分 author／pack／product 三域，判本操作是否 W1 產品 DEV。寫 `applicability` 入 D1 ledger：domain、effect、owner、scope。 | 真 root／scope／effect class | ledger 條目＋hash；與 05 authority 對讀 | 把 pack DRAFT 當 product DEV → `ECP_NOT_GRANT` | D1 |
| `DEV-EFF-01` | Effect tokens：以 `READ/DRAFT/DEV/OPS/USER/RELEASE` 明示；未知 token 不由路徑或檔名推定。ledger 記 token 來源。 | manifest authority／owner grant | token＋來源 locator；未知 → 0 寫入 | 未知 effect 默認 READ → `EFFECT_UNBOUND` | D1 |
| `DEV-PRE-01` | Precondition 1：live `root`、`HEAD`、`branch`、`dirty`、`untracked`、allowed roots、ACL、scope。以 `git rev-parse --show-toplevel/HEAD`、`status --porcelain=v2`、`branch --show-current`、ACL probe 取真值。 | repo 可讀、git 可執行 | `repo_probe.json`（root/head/branch/dirty/untracked/acl） | 缺任一 → `REPO_BINDING_UNBOUND`；錯 HEAD 停 | D1 |
| `DEV-PRE-02` | Precondition 2：每個 target 的 preimage raw bytes／SHA-256，或明確 `ABSENT`。新檔不得以空檔冒充 preimage。 | 逐檔 `Get-Item`／`Get-FileHash` 或 Python | `preimage[]`（path/bytes/sha256/absent） | synthetic preimage → `PREIMAGE_UNBOUND` | D1 |
| `DEV-PRE-03` | Precondition 3：真 operation class 與 effect class；非 W1 產品 effect 不執行。ledger 記 op id→effect。 | effect registry／manifest | op/effect join | 由檔名推定 → `EFFECT_UNBOUND` | D1 |
| `DEV-PRE-04` | Precondition 4：Owner scoped grant（subject/scope/roots/writes/effect/expiry/revoke）＋真 OS/Repo ACL；不以 `permit=true` 代替。 | 本輪 Owner 裁決＋真 ACL | `authority.json`：grant ref、acl、principal | 無真權仍寫 → `FALSE_AUTHORITY` | D1 |
| `DEV-PRE-05` | Local toolchain／output root：Python 3.11、Git、CODEX entry、隔離 output root；不得寫全域。 | 版本探測；root 存在 | `toolchain.json`＋output root | 寫全域／來源根 → `OUTPUT_ROOT_INVALID` | D1 |
| `DEV-WS-01` | WriteSet 1：Guide renderer（`guide_nf.py`）與其 render/negative tests；只產 thin text／advice，不發 Grant。 | D2 完成；preimage | 檔 diff＋`render_thin` POS/NEG raw | 擴 scope／寫原 Guide → `WRITESET_VIOLATION` | D3 |
| `DEV-WS-02` | WriteSet 2：Bridge native reader／legacy projection（`bridge_nf.py`、`nf_reader.py`）；六檔直讀、舊投影另檔。 | 05/schema/六檔真 bytes | `inspect_package` 回 5+1＋source refs | 改原 reference parser → `WRITESET_VIOLATION` | D2 |
| `DEV-WS-03` | WriteSet 3：BodyResolver（`body_resolver.py`）；canonicalize／strict parse／span／size／link 防護。 | root／limits／fixture | resolver POS＋path/UTF8/dup/oversize NEG raw | 繞 containment → `PATH_OUTSIDE_ROOT` | D3 |
| `DEV-WS-04` | WriteSet 4：Host facade／consumer adapter（`host_facade.py`、`w1_consumer.py`）；只輸出實際 invoked/served/consumed，不偷裝 Host。 | P03 entry；真 host probe | consumer action/readback＋stage ledger | 以 facade 冒 install/serve → `HOST_PENDING` | D4 |
| `DEV-PROH-01` | Prohibition 1：不改 W0/LastGood/M/B/WM/W1M/舊 primary；只讀。 | 來源 hash 基線 | outside diff＝0 | 任一原件變更 → `SOURCE_MUTATION` | D1–D7 |
| `DEV-PROH-02` | Prohibition 2：不改 frozen Case/Oracle/Registry；需要新預期時建新版本＋新 hash。 | 13×2 asset hash | 新 oracle 獨立版本；舊 hash 不變 | 改 oracle 求綠 → `ORACLE_DRIFT` | D5 |
| `DEV-PROH-03` | Prohibition 3：不讀密鑰／未授權外部資料；不跨根、不 link 逸出。 | secret scan pattern；root containment | 無 secret、no outside read/write | 讀 secret／越根 → `SECRET_OR_ESCAPE` | D1–D7 |
| `DEV-PROH-04` | Prohibition 4：不以 `git revert`／`reset --hard`／`clean -fd` 代替 OPS 恢復；產品 DEV 復原用 preimage／reverse patch。 | preimage＋staging | reverse patch／readback | 用 revert 代 restore → `RECOVERY_KIND_MISMATCH` | D6 |
| `DEV-OP-01` | Operation 1：live RepoContext 探查（同 PRE-01）並固定 `repo_ctx_ref`；非 Git 則 `NON_GIT_FILE_CONTEXT`＋snapshot。 | root 可讀 | `repo_ctx_ref`（含 non-git 判定） | 假 HEAD／假 git → `REPO_BINDING_UNBOUND` | D1 |
| `DEV-OP-02` | Operation 2：逐 target preimage／ABSENT；D6 repair 前重查。 | 逐檔工具 | preimage hash 表 | preimage 漂移 → `PREIMAGE_DRIFT` | D1/D6 |
| `DEV-OP-03` | Operation 3：只寫 exact WriteSet；post 以 diff／tree check 證 outside 不變。 | WriteSet 清單 | `git diff --name-only` 或檔案樹 diff；outside＝0 | 全 repo glob／越檔 → `WRITESET_VIOLATION` | D2–D6 |
| `DEV-OP-04` | Operation 4：真 callable 的 POS/NEG，不只 policy：四 API 對六檔 fixture、Guide 對兩模式、九鍵對兩期、BodyResolver 對邊界。 | entry 可執行；fixture 凍結 | 每 API POS＋NEG raw／exit | 只跑 rule／policy → `CALLABLE_UNVERIFIED` | D3–D5 |
| `DEV-OP-05` | Operation 5：postimage SHA、diff、test raw、exit；raw 唯一 run_id，不覆寫正負例。 | 操作完成 | `post/`＋`raw/` 檔＋SHA | 無 raw 宣 PASS → `OBSERVATION_RAW_MISSING` | D2–D6 |
| `DEV-OP-06` | Operation 6：真 receiver 同 scope 讀回實際 output；不只比 hash。 | receiver 可達 | `readback.json`（consumer/scope/bytes/sha） | 只 hash 不比內容 → `CONSUMER_UNVERIFIED` | D4/D7 |
| `DEV-ADP-01` | Adapter 1：Guide 只建議／薄 prompt，`permission_state=NONE_GRANTED`；advice 不得升 WorkOrder。 | 原 Guide 契約 | thin prompt＋advice fixture | advice 發 Grant → `FALSE_AUTHORITY` | D3 |
| `DEV-ADP-02` | Adapter 2：Bridge 唯讀；context constraint 不等 Grant；不寫原 canonical。 | 授權 root 唯讀 | response fixture＋no-write raw | 寫原 canonical → `WRITESET_VIOLATION` | D3 |
| `DEV-ADP-03` | Adapter 3：BodyResolver 完整 path／strict parse／span／line SHA；unknown 保真或拒。 | limits＋fixture | 6 類 NEG raw | 丟 unknown → `ABI_LOSSY_CROSSWALK` | D3 |
| `DEV-ADP-04` | Adapter 4：Host facade 依真 invoked/served/consumed 分帳；不把 Skill bytes 或 exit 0 升格。 | host probe | stage ledger | 升格 → `HOST_PENDING` | D4 |
| `DEV-POST-01` | Postcondition 1：六檔＋manifest 五 digest；15 舊血緣另帳、不混 canonical。 | 五 MD 真 bytes | 05 pack_files 5/5；外置 seal | 05 自嵌／雙 canonical → `MANIFEST_CYCLE` | D7 |
| `DEV-POST-02` | Postcondition 2：每 Case fixture/oracle SHA 與 03/05 join 一致；舊 oracle 不改。 | 26 assets | join 表全 match | 改舊 oracle → `ORACLE_DRIFT` | D5/D7 |
| `DEV-POST-03` | Postcondition 3：六身份在 00–04、05、asset scope 一致；第六鍵讀時合成。 | 05 raw bytes | `identity_check.json` | 任一鍵漂移 → `IDENTITY_MISMATCH` | D7 |
| `DEV-POST-04` | Postcondition 4：planned claims 不冒 actual；每 claim 有 evidence class。 | claim ledger | `claims.json`（false/NOT_RUN） | 未跑填 PASS → `AS_BUILT_OVERCLAIM` | D7 |
| `DEV-POST-05` | Postcondition 5：來源／未授權目標不變、diff 可回取；交付根外無寫。 | outside canary | canary unchanged＋diff | 來源變更 → `SOURCE_MUTATION` | D7 |
| `DEV-RB-01` | Readback 1：新六檔 guard/結構 readback；舊 guard 只對 legacy schema，不判新包 PASS。 | 新 validator | `nf_pack_guard verify` 真 exit/raw | 用舊 guard 判新包 → `GUARD_DOMAIN_MIX` | D7 |
| `DEV-RB-02` | Readback 2：Case/raw/source 真 join，非摘要；每 raw 有 run_id。 | raw 已產生 | join 表＋raw locator | 摘要冒 raw → `EVIDENCE_LAUNDERING` | D5–D7 |
| `DEV-RB-03` | Readback 3：真 SHA／fixture／oracle replay；比 expected語義，不只 exit 0。 | 凍結 pins | replay raw＋verdict | 只 exit 0 → `SEMANTIC_MISMATCH` | D5 |
| `DEV-RB-04` | Readback 4：真產品 POS/NEG raw、獨立核驗（不同 session/worktree），不只 rule。 | Checker 分立 | independent raw＋finding | Maker 自簽 Independent → `FALSE_INDEPENDENT` | D6/D7 |
| `DEV-IDEM-01` | Idempotency 1：同 identity/revision/operation key 已成效 → no-op，不重寫。 | op key | `noop` readback | 重複寫入 → `IDEMPOTENCY_VIOLATION` | D2–D6 |
| `DEV-IDEM-02` | Idempotency 2：暫時 I/O 只能重試 1 次；`UNKNOWN` 先 reconcile，不盲重試。 | raw 狀態 | retry 記錄＋ reconcile | 盲重試 → `UNKNOWN_BLIND_RETRY` | D6 |
| `DEV-IDEM-03` | Idempotency 3：LastGood／同卷 staging／reverse patch／diff；保原 raw。 | LastGood 已存 | restore readback | 刪證據／destructive reset → `RECOVERY_KIND_MISMATCH` | D6 |
| `DEV-PERM-01` | No DEV grant：本 ECP 不授權任何寫入；無有效 grant／ACL 只做 READ/DRAFT。 | authority 檢查 | 0 產品寫入 | 以 ECP 當 Grant → `ECP_NOT_GRANT` | D1 |

**合計 38／38**；每列均保原 `PRE/WS/PROH/OP/ADP/POST/RB/IDEM/PERM` 語義。原 27 個 `ORIGINAL_DOMAIN_HOLD` 仍在原域未閉合；本表只承接 Generic 安全與可執行責任。

---

<!-- source: 01_W1_DEV_ECP.md:169-180 sha256=bb72219cff7137fb6df90277c12d501f09ea1e908b210076c01bd4d1f6f1eb8e -->
## 3｜D1–D7 建造操作（文件／產品分界）

| 步 | 本輪實際狀態 | 證據 |
|---|---|---|
| `D1` | **DONE_LOCAL**：worktree、HEAD、branch、ACL、preimage、output root 已核 | `nf_r2_inspect_probe.json`、worktree `git status` |
| `D2` | **DONE_MINIMAL**：`W1/impl/w1_nf_reader.py` 六檔 schema dispatch／四 API-like／BodyResolver／strict JSON | 16/16 unittest；`inspect` raw |
| `D3` | **PARTIAL**：Guide/Bridge 的 explain/render/compare 已有最小 native 實作；TPM 四契約與 Guide 九鍵 verifier 尚未建 | `explain`/`render`/selftest |
| `D4` | **NOT_RUN**：第二不同包、獨立 consumer、Host served/consumed | — |
| `D5` | **NOT_RUN**：13 原案真 runner（fixture/oracle 已凍結） | assets 26 |
| `D6` | **PARTIAL**：本 reader 的 mutation 16 案已 fail-closed；產品 FirstFail loop 未跑 | unittest |
| `D7` | **PARTIAL**：本文件包已 seal；repo commit/push 待執行 | seal |

<!-- source: 01_W1_DEV_ECP.md:181-189 sha256=a0e7badc5f88d411130a89dd43c69f1eca35a23ec317a23ee3163e365d715d81 -->
### D1 Bootstrap 與 LastGood

1. 真 probe：`git -C <root> rev-parse --show-toplevel`、`rev-parse HEAD`、`branch --show-current`、`status --porcelain=v2`；`python --version`、`git --version`、`codex --version`。若 `<root>` 非 Git，記 `NON_GIT_FILE_CONTEXT`＋檔案快照。
2. 讀 05→00→01/02/03/04，回報 `next/op/required inputs/expected/stop/resume`，形成 `bootstrap_consume.json`（`BOOTSTRAP_CONSUME≠W1_PRODUCT_CONSUMED`）。
3. 保存 LastGood 指標（`last_good_ref`）與本輪 staging 路徑；不得覆寫來源。
4. 建 `authority.json`：Owner 裁決 ref、scope、roots、effect classes、expiry/revoke、ACL/principal probe、exact WriteSet、preimage/ABSENT。

**本輪實際**：D1 文件 probe 已完成；產品 repo 寫入 `NOT_ADMITTED`（ACL deny），bootstrap 接收已完成（見證據附件 E7）。

<!-- source: 01_W1_DEV_ECP.md:190-197 sha256=3155244b9854db518ececf35185a0ba51afa942205979d72d591d5015cd02eb8 -->
### D2 ABI／reader

- **已建** `W1/impl/w1_nf_reader.py`：嚴格讀 `FHS5.PLP.W1.SourceManifest.NF@1`、五 MD、assets、sources、identity、digest、seal、DAG、ID set。
- **已建** 四 API-like：`inspect_package`／`explain_slice`／`render_agent_context`／`compare_context`；`resolve_body` 為 span reader。舊 `w1_bridge_reference.py` 保留為 legacy parser／安全參考，不直接判新 schema PASS。
- **已建** `W1/check/test_w1_nf_reader.py`：16 tests（real pack、full sections、untrusted marker、span、compare、byte flip、missing file、dup key、NaN、path traversal、identity、drop DEV、DAG cycle、asset digest、seal mismatch）。
- **實際驗收**：`inspect` 回 5 files／38 DEV／29 OPS／13 cases／26 assets／42 sources／14 holds；`selftest` 4/4 PASS；unittest 16/16 OK。
- **尚未**：legacy 15 projection 的 `projection_of_sha256` 僅在舊 consumer 需要時生成；本輪未生成。

<!-- source: 01_W1_DEV_ECP.md:198-205 sha256=d3d5cf284a52cc7894041b8fbd2011fc0fb53dd546b8fb23bec9e843e5aca17e -->
### D3 產品核心（TPM／Guide／Bridge）

- `tpm_contracts_nf.py`：同 work identity 產 PI／PD／DEV／OPS／TQAEP 五視圖；缺 B／無源 gate／格式對但 bytes 錯 → 拒。
- `guide_nf.py`：四原函式＋四 NF 函式 adapter；`PACKAGE_FIRST`／`CONTEXT_AUGMENTED`；九鍵 verifier 從真 file/receipt 讀，不用 caller bool。
- `body_resolver.py`：canonicalize＋strict JSON＋span＋size＋link 防護。
- `bridge_nf.py`：`explain_slice`／`render_agent_context`／`compare_context`；完整 Clause/Parent/Child/NEG/Exception；unknown 不丟。
- 驗收：每 API 至少 1 POS＋1 NEG raw；九鍵每鍵變／缺期／跨 scope 各 1 NEG；BodyResolver 至少 path／UTF8／dup／oversize／symlink 五 NEG。

<!-- source: 01_W1_DEV_ECP.md:206-211 sha256=d254919167c0ede7e5f3279baa16294bbe58b3ec003b37da910a3f6455d42861 -->
### D4 Native consumer 與第二包

- `w1_consumer.py`：讀 context（或直接讀六檔），執行一個受界、可觀測、不涉 W2 保護效果的任務（例如：抽取指定 Case 的 Requirement/Child/NEG 並生成受 scope 約束的 checklist），輸出 action／readback／scope echo。
- 第二個非 briefcheck 小包：任何同 schema 的不同 subject/scope 工作包（可由 W0/W1 真材料構造），不得硬碼本包 ID。
- 驗收：consumer 真 parse/use；錯 pin／缺 clause／scope 擴張拒；第二包重用同一 API。

<!-- source: 01_W1_DEV_ECP.md:212-217 sha256=68f1ad328d63ab759729437707b656692439c04802d526548ddbe6c52f6df953 -->
### D5 凍結測例

- 13 原案 fixture/oracle 已在本包 `assets/`（26 檔）凍結；runner 從真 entry/help 得，未建則 `BUILD_MINIMAL`。
- N01–N04/N10/N11 建立子例 fixture（隔離根），每例 expected／firstfail／raw 欄位先凍結再跑。
- 未跑案件一律 `NOT_RUN`；不得填假 exit／sha。

<!-- source: 01_W1_DEV_ECP.md:218-222 sha256=7a5090cac6f16bb929a70f68c293f2e2d18f31e22ca5bde1587ffc23d70a5f76 -->
### D6 最小 repair

- FirstFail → 根因（source/contract/capability/authority/environment/implementation/oracle/consumer/architecture）→ ChangeCone → 只在 scope 內修 → 受影重驗。
- 同 finding 最多兩次**有實質差額**的修補；暫時 READ I/O 只重試一次；無新差額／同首錯不變／真權缺 → 停受影，列 LastGood/Next/Resume。

<!-- source: 01_W1_DEV_ECP.md:223-230 sha256=737a13b5155c0e71dbeed483cad518c33c3b19a7e957e90f31d8003f4a3a90bb -->
### D7 Seal／handoff

- 五 MD 定稿 → 05（含真 SHA/bytes/lines）→ 外置 seal（05 SHA、五 MD、assets）。
- fresh receive：從新根重算 5+1、assets、identity、DAG、ID set；錯 pin 拒。
- 只在真 grant 下 commit/push；本輪 `NOT_ADMITTED`，不改 GitHub。

---

<!-- source: 01_W1_DEV_ECP.md:231-253 sha256=c54b0a716c9a86e9eda77f1b86d6e72c564d7b3ac1ab44a7611f716383e579ca -->
## 4｜Exact WriteSet（產品階段）

| Target（W1 產品工作區相對路徑） | 型態 | Preimage |
|---|---|---|
| `W1/impl/nf_reader.py` | 新增 | `ABSENT` |
| `W1/impl/bridge_nf.py` | 新增 | `ABSENT` |
| `W1/impl/body_resolver.py` | 新增 | `ABSENT` |
| `W1/impl/guide_nf.py` | 新增 | `ABSENT` |
| `W1/impl/tpm_contracts_nf.py` | 新增 | `ABSENT` |
| `W1/impl/w1_consumer.py` | 新增 | `ABSENT` |
| `W1/impl/host_facade.py` | 新增 | `ABSENT` |
| `W1/check/test_nf_reader.py` | 新增 | `ABSENT` |
| `W1/check/test_guide_nine_keys.py` | 新增 | `ABSENT` |
| `W1/check/test_bridge_body.py` | 新增 | `ABSENT` |
| `W1/check/test_consumer.py` | 新增 | `ABSENT` |
| `W1/evidence/**/raw/**` | 新增 | `ABSENT`（唯一 run_id） |

若工作區已有同名檔，該檔改列 `MODIFY` 並在 preimage 記 bytes/SHA；無 preimage 不得覆寫。任何未列 target 皆不可寫。

**禁止**：全 repo glob、`git reset --hard`、`git clean -fd`、force push、改原 oracle／W0/M/B/WM/W1M/舊 primary、讀 secret／API key、未授權外部 effect、以 `git revert` 代 OPS 恢復。

---

<!-- source: 01_W1_DEV_ECP.md:254-269 sha256=c2d2054f7ccf959e2a7c20face0404adab2976c100615d3b15eeee8604d335e2 -->
## 5｜Command／Expected／Recovery

| 操作 | Planned command（真 entry 由 `--help` 具體化） | Expected | Recovery |
|---|---|---|---|
| Pack 結構驗證（本輪已跑） | `python tools/nf_pack_guard.py verify --root <pack_root>` | exit 0；5/5、26 assets、ID/DAG/identity/seal 全過 | 修受影檔；不改來源 |
| Reader／API（本輪已跑） | `python W1/impl/w1_nf_reader.py inspect --pack <pack_root> --out <raw>` | 5／38／29／13／26／42／14；exit 0 | reverse patch；保 raw |
| Reader tests（本輪已跑） | `python -m unittest W1/check/test_w1_nf_reader.py -v` | 16/16 OK；POS＋NEG | 只回受影 |
| Guide 九鍵 | `python -m pytest W1/check/test_guide_nine_keys.py -q` | 9 鍵逐變＋缺期／跨域／單 SHA 全拒 | 只回受影 |
| TPM 四契約 | `python -m pytest W1/check/test_tpm_contracts.py -q` | 四契約同 identity；缺 B／無源拒 | 保原契約 |
| Consumer | `python W1/impl/w1_consumer.py --pack <root> --task <bounded_task> --out <approved>` | parsed action/readback；錯 pin 拒 | 刪本次 output；重讀 |
| 13 案 | `python W1/check/run_cases_nf.py --pack <root> --out <approved>`（建造後） | 每案 POS/NEG raw；未跑 NOT_RUN | 受影重跑 |

**UNKNOWN**：timeout／partial／exit 0 但語義錯 → 先 readback；已成效 no-op；未成效且 preimage 仍符合、grant 仍有效、操作 idempotent 才重試一次。不得把 UNKNOWN 當 0／false。

---

<!-- source: 01_W1_DEV_ECP.md:270-280 sha256=4c95aad20e18b9ea632365d1d5582eb6458e9a80e9486185d49744a07e617606 -->
## 6｜Bootstrap 接收實錄（本輪）

| 項 | 實際 |
|---|---|
| 入口 | 05 `schema`＋00 identity／§5 DAG |
| 讀取 | 5 MD＋05 strict JSON＋26 assets（真 SHA 重算） |
| 回報 | `next=P01`、`op=真 H0/六檔 pins 核對與 CapabilityLedger`、`required inputs=repo root/ACL/entry/第二包`、`expected=文件全過＋bootstrap raw`、`stop=錯 pin／無 ACL／未知 effect` |
| 狀態 | `BOOTSTRAP_CONSUME_ACTUAL`；`W1_PRODUCT_CONSUMED=NOT_RUN` |

---

<!-- source: 01_W1_DEV_ECP.md:281-283 sha256=eb3c66f812f60f20a7c50895603ba1ced667f580266ab59e4be3b86e2514a111 -->
## 7｜NotCovered

產品 repo 寫入（ACL deny）、真 W1 entry 建造、13 案真 runner、CODEX served/consumed、第二不同小包實跑、GPT CHAT/WORK/HERMES、Windows symlink/reparse 真攻擊、W2–4、Independent、Release。以上不因文件合格而消失。
