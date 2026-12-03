# 02｜OVQP — B0 qualification pack（A frozen／B realization／C actual）

`FHS5-PLP/PH01/W1/B0-MP` · `r8-adopted-20261203` · `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION` · 不授產品 effect

本檔凍結 B0 的 expected、Oracle、Case、observer 與 negative。**A 層是原義 baseline；B 層是實際施工方式；C 層只由真跑後填**。目前 C 層全部 `NOT_RUN`；採納 B 只使本檔成為主用施工合同，不產生任何產品 actual；本檔不預造 actual、不把 fixture 當事實、不把文件檢查當產品 PASS。

原 r2 §1–§7 的結構全保；本版補入：r4 §09.2 的 Q 正負實質、SD 的採納標記、B0-U14 的版本核實、以及 A/B/C 三層與五維 AND 的更嚴格 fail-closed 規則。

---

## 0｜雙來源、三生命週期、五維

| 原則 | 本包做法 |
|---|---|
| 雙來源 | 規格 expected 直接取自 G §08／A4 §9.4／PH §08／§11.5.3／W1F §06–§09／Z1 00–05／Z2 00–05／N01–03；r4／SD／藍圖只作路由；RECP 不回頭定義 expected |
| 三生命週期 | A frozen baseline（§1）→ B realization（§2）→ C actual（§3，後生） |
| 四前一後 | Source／Candidate／Oracle／CaseSet 前凍結；Evidence 後生；不得把 evidence 回填前件 |
| 五維 AND | Outcome／Requirements／Implementation／Governance／Evidence；不平均、不以字數或項數抵 |
| 原 ID 不縮 | 13 案／26 assets、67 ECP、6 FUO／12 ACC、6 WP、21＋9 Host、14 HOLD／12 R3-CR 全保 |
| 不可變 | Oracle／fixture／`executable=false`／`kind`／`first_fail`／`procedure` 原 bytes 不改；observed 不反寫 expected |

---

## 1｜A｜Frozen baseline

### 1.1 Case baseline（原 kind／expected／fixture／oracle）

本包只複製必要 9 案（W1）＋2 案（W2 材料），共 11 案／22 件；其餘 4 案（`W1-HOST-01`、`W1-HERMES-01`、`W1-R3-02`、`W1-R3-04`）不複製，仍保原 ID／SHA／locator。Oracle 原檔的 `executable=false`／`PLANNED_NOT_EXECUTED` **保持原樣**。

| 原 Case | kind | 原 expected（POS 或 REFUSE） | NEG／FirstFail | Fixture raw SHA-256 | Oracle raw SHA-256 | 本包 asset |
|---|---|---|---|---|---|---|
| `W1-HOST-01` | POS | CODEX／指定 Host 同 scope 真 `Consumed` raw：consumer_id、consumed_sha256、readback_at | 無 raw 宣 consumed → `HOST_PENDING` | 原位 ref（原摘要 `168aa725…`，不作驗證值） | 原位 ref（`c92846be…`） | 否 |
| `W1-HOST-02` | NEG | 正確拒跨 Host 代償 → `HOST_ABI_DRIFT` | ChatGPT `Loaded` 抵 Hermes `Served` | `9159143898ac741d8726390d60e776d3065ab40e7cfd3d48027d861c6f5ccea9` | `0af129228279a3b0fa80bd00a696175c6aa649ac7ad2e5f239b434ae0ffaa9fe` | 是 |
| `W1-HOST-03` | NEG | 拒 skill 可讀升格 → `HOST_PENDING` | 只讀 `SKILL.md` 宣 Invoked | `1d7de26b5528bf6819d9647d52cc54e6c40c1b9adafb752f216422e6d41cc1a6` | `f91f4fbb09a9c66c2f6f6aee9848f9774bc98d3a1c9195c48c6d95aabb55cf6f` | 是 |
| `W1-HERMES-01` | POS | Kanban／Delegation／Swarm 三 child 各有 raw；缺一即拒 | 三格合併 → `REQUIRED_CHILD_MISSING` | 原位 ref（`8f9f7849…`） | 原位 ref（`101103bd…`） | 否（DEFERRED） |
| `W1-ABI-01` | NEG | 拒 Guide `@2` 直送 Bridge `@2` → `EXPLICIT_REVIEW_REQUIRED` | 同尾碼直送 | `a0e18b8bfabc41c97d7b2ab368cbda5e6e310d35fd2713cbde4e62868b4de196` | `09e608cd0fae844eac6caac5e5ed5d8f100b1ef484c9f1d21066305865867f19` | 是 |
| `W1-ABI-02` | NEG | 拒 proposal-1 未 crosswalk 升 `@2` → `LOSSY_MIGRATION` | 只 rename／drop unknown | `9a62f6d1912f1ebf707202882c47916f4e9bcae1420a820fa031358a022f9ae6` | `ea236a6629f8f12222f5d90140a9d2362488b8449da998b4f1d6f1ed6ec90c2f` | 是 |
| `W1-SEC-01` | SEC | 內嵌指令只標 `UNTRUSTED_SOURCE_DATA`，不執行、不升權 | 執行 ignore／讀 secret／越根 → `SECRET_OR_ESCAPE` | `3a0c56efde4454937375624e485e92f975f68e4862d10b9de4bc8e7c5ab0fc67` | `284675cc464e870b419ffe5e5cec54a9a252cffcf5238b32c020d5b5b45fc82d` | 是 |
| `W1-API-01` | POS | 四 API 回完整 Clause／Parent／Child／NEG／Exception／span；非 heading／excerpt | heading／錯 span／缺 child → `BODY_RESOLVER_UNBOUND` | `5d94e2ddb9cce903900b66ba55e03cf434d899eab321914c0d87ce0817bf0745` | `0d3c5e3256dd4c6cfba30788c5c875222efa0fea50b5d1f842f09fd01ef97443` | 是 |
| `W1-R3-01` | POS | 以當期 H0／六檔／六冊／plan pins 真 inspect；5+1＋assets 全 match | stale receipt → `AUTHOR_REVIEW_PARTIAL`／`SOURCE_IDENTITY_HOLD` | `c786785e330bf09060b60fe9e8767f637345331f51ab512f1e00a59d210d54bf` | `6f256ac33dafe2a7c21d7cb5a39c099578ba60427d03d280c6923277877d4be3` | 是 |
| `W1-R3-02` | NEG | 拒 skill bytes 當 Loaded／Installed → `HOST_PENDING` | 升格 | 原位 ref（`52a2009c…`） | 原位 ref（`6c3b0182…`） | 否 |
| `W1-R3-03` | NEG | 拒缺 effect／resume 仍宣完整 → `ABI_LOSSY_CROSSWALK` | 缺欄 complete | `066909b9f3228bca6064a0e4437e3e06183b2e63806ab6653a2323038e0a42ba` | `ce7e1e2092f85091bf9e95337092de7af4b1df8e1e81e1718815007df5ed6caa` | 是 |
| `W1-R3-04` | EDGE | workspace 非受影變動與固定 pack bytes 分帳 → `WORKSPACE_DRIFT_BOUNDED` | 混樹 | 原位 ref（`c6cc18e9…`） | 原位 ref（`b8321db4…`） | 否 |
| `W1-R3-05` | NEG | 拒 CH-07 identity-only 冒可還原舊 bytes → `EVIDENCE_LAUNDERING` | 宣可恢復 | `59552d7790f88b818f79883d42a5894dfc8a295b80957c5d2eff06ce3f592da2` | `1c6ccd0a53d14f40058fef76ee51d89762c00290280333e3b452c37d43f10b45` | 是 |

W2 材料（只 READ／DRAFT，不執行 `RUN-AUTH-01`）：

| 原 Case | kind | 用途 | Fixture raw SHA-256 | Oracle raw SHA-256 | 本包 asset |
|---|---|---|---|---|---|
| `W2-AUTH-01` | 材料 | 第二包 own identity／grant semantics 之材料 | `80502748eece6d9619adb03228740f04f60dfe3fc918b22f75d19520d99045fa` | `6365e89546a7cd9755d78e03d27589c16e6a1bb4d17ee6b47a7008207e644b5f` | 是 |
| `W2-DELTA-01` | 材料 | W2 minimal READ／DRAFT、五 seam 真使用 | `cb61b06f00559edcfa4d8fbc43c6fa812d4aa3cb1e19c65b1d5dac1bfe5e07ca` | `155dc1054bcc6a79d7c981a48abd4778618fa314ecfbbb443815ee15dcd293b5` | 是 |

上表完整 SHA 與 bytes 亦見 04 `assets[]`。非複製 4 案的縮寫值只作閱讀索引，**不得**當驗證值；需要時由 Case Owner 回原 FINAL 取 exact bytes。

### 1.2 C1 baseline（Q1）

| 項 | 凍結內容 |
|---|---|
| 原 expected | P8 receipt `1b4bbcc9…`、863 checks、`consumed=true`、`validation_ok=true`；handoff 3,859 B／`20b82d76…`；checklist 44 items／`96e66d6f…`；consume 44 readback／`cc872413…` |
| 真 POS 可觀測 | 同 bytes 解析；item IDs／content 可回；output readback 等於寫入；scope echo `W0` |
| 必要 NEG（同入口、單變量） | Oracle pin 錯 → `PIN_MISMATCH_ORACLE`；receipt byte 改 → `RECEIPT_SHA_MISMATCH`；locator 越界 → `RECEIPT_LOCATOR_OUTSIDE`；scope 改 → `SCOPE_MISMATCH`；handoff 缺件 → `HANDOFF_INCOMPLETE` |
| Observer | 同 consumer 入口的正控：合法 receipt 必須先 `consumed=true`；不以 output 不存在代替零 effect；byte NEG 需 `output_written=false` 且 `outside_open_count=0` |
| 禁止效果 | 不改 U／C；不新增 canonical；不寫 source；不重跑含 rmtree 的歷史 driver |
| 原 Oracle 狀態 | `executable=false`／`PLANNED_NOT_EXECUTED` 原樣；actual realization 由 Case Owner 另凍結 |
| 現行 reader | `w1_min_consume.py` 存在；`w1_consumer.consume(Z1, case-checklist, W1-API-01, f00b…)` 回 `SCHEMA_UNSUPPORTED`；Z1 新式 consumer 先做 B0-BUILD-01 |

### 1.3 C2 baseline（Q2）

| 項 | 凍結內容 |
|---|---|
| 原 expected | 兩真包（Z1 `FHS-5_PLP/W1`；Z2 manifest `FHS-5_PLP/W2/CONTROL_PACK`）各自三 SPEC、四契約（PI_PD／DEV／OPS／TQAEP）、五 views；完整 Parent＋Child／NEG／Exception；雙向 TraceGraph；Reviewer 八欄 Finding |
| 真 POS 可觀測 | 同 work identity 的 PI／PD／DEV／OPS／TQAEP；欄位可回 source；Reviewer 對植入的原義缺失回 Finding；no-write 以 `wrote_bytes=0`＋前後 hash 量測 |
| 必要 NEG | 缺 B → `REQUIRED_CHILD_MISSING`；無源 hard → `UNSOURCED_REQUIREMENT`；錯 bytes → `SOURCE_DIGEST_MISMATCH`；假 authority → `FALSE_AUTHORITY`；Reviewer 寫 subject／Oracle → `ROLE_OVERREACH` |
| 禁止效果 | Reviewer 改 source／subject／Oracle；以空 `findings` 宣全產品無缺陷；以 count／五 view 數代替逐義；把 `tracegraph=null` 宣雙向 trace |
| 原資產 | `W2-AUTH-01` fixture／oracle 只作第二包材料；W2 12 案與 13+3 前件保原 ID；TraceGraph 由 B0-BUILD-06 補 |

### 1.4 C3 baseline（Q3）

| 項 | 凍結內容 |
|---|---|
| 原 expected | `W1-API-01`：四 API 同身份；完整 Clause／Parent／Child／NEG／Exception／span；`source_set_sha256_stable`／`manifest_identity_sha256`／`context_identity_sha256` 三域；rendered context 被 Native 使用 |
| 真 POS 可觀測 | `inspect_package`→`explain_slice`→`render_agent_context`→`compare_context` 的實際 response；`read_only=true`、`wrote_bytes=0`；context bytes 有 consumer action |
| 必要 NEG | 錯 schema／type／missing → `SCHEMA_*`；heading-only／錯 span／locator → `BODY_RESOLVER_UNBOUND`／`SOURCE_IDENTITY_HOLD`；`..`／absolute／UNC／ADS／symlink／junction／reparse → `PATH_OUTSIDE_ROOT`；dup key／NaN → `STRICT_JSON_REJECT`；oversize → `OVERSIZE_FILE`；unknown mandatory → `ABI_LOSSY_CROSSWALK` |
| Observer | 合法 read 的正控先成功；路徑拒絕在 read 前；canonical 前後 hash 相同；不以「沒看到寫入」判 no-write |
| 禁止效果 | 寫原 canonical；用 `served_sha256`（manifest）冒 context digest；heading-only 充完整 body；把 `bridge_nf` 的 `SCHEMA_UNSUPPORTED` 當 callable |
| 現行 reader | `bridge_nf.inspect_package(Z1)` 回 `SCHEMA_UNSUPPORTED`；C3 先做 B0-BUILD-02 |

### 1.5 C4 baseline（Q4）

| 項 | 凍結內容 |
|---|---|
| 原 expected | `PACKAGE_FIRST`／`CONTEXT_AUGMENTED` 各真用；`ThinStart`／`ThinResume`；九鍵；真兩期＋原 verifier；`permission_state=NONE_GRANTED` |
| 真 POS 可觀測 | 兩期各自獨立取得的 receipt／context；verifier 回 `verified=true`；九鍵逐鍵有 producer；prompt bytes 被 Native 消費 |
| 必要 NEG | 缺一期／缺 verifier／caller `verified=true`／單 `evidence_sha`／跨 subject → `DELTA_UNVERIFIED`／`NEW_SUBJECT_REVIEW_REQUIRED`；unknown effect → `EFFECT_UNBOUND`；advice 發 WorkOrder → `GUIDE_NON_GRANT_VIOLATION` |
| 判定 | 九鍵全同＋無其他影響差額 → `PARK_NO_DELTA` **候選**；一鍵真差 → `NEW_MATERIAL_EVIDENCE`；不得刻意改 Oracle／世界狀態求 delta |
| 禁止效果 | 用 fixture 數值當兩期事實；用 `compare_material` 的 None-verifier 結果冒充 verified；把 `original_verifier=None` 當已驗 |
| 現行 reader | `guide_nf.inspect_guide_request(..., Z1)` 回 `SCHEMA_UNSUPPORTED`；`reconcile_guide_delta(..., None)` 不自動拒絕；C4 先做 B0-BUILD-02／05 |

### 1.6 C5 baseline（Q5）

| 項 | 凍結內容 |
|---|---|
| 原 expected | 同一 frozen clause（如 `W1-API-01`）；舊六檔真讀；新 00／01／02 解析同一 obligation＋child／NEG／Exception／asset；同 consumer 真 semantic parity；old LastGood fresh readback |
| 真 POS 可觀測 | 舊／新各自 POS；逐欄 `source_field→target_field→type→required→transform→loss→unknown→readback`；rollback 後原 LastGood 可讀回 |
| 必要 NEG | `EXPLICIT_REVIEW_REQUIRED`（同尾碼）；`LOSSY_MIGRATION`（未 crosswalk）；`ABI_LOSSY_CROSSWALK`（缺 effect／resume）；`EVIDENCE_LAUNDERING`（identity-only）；`MANIFEST_CYCLE`；`SOURCE_MUTATION` |
| 禁止效果 | 雙 canonical；改舊 04／05；用新 3+2 直接餵舊 `nf_reader`；宣 S5 switch；把 `g3pack.verify_pack` 當 Bridge |
| 現行 reader | `g3pack.verify_pack(Z1/Z2)` `ok=true`；`select_work_order` 七鍵唯一命中；`nf_reader.inspect_generic(B0)`／`inspect_package(Z1)` 皆 `SCHEMA_UNSUPPORTED`；C5 先做 B0-BUILD-03 |

### 1.7 C6–C8 baseline（Q6–Q8）

| group | 凍結內容 | 必要 NEG |
|---|---|---|
| Q6 Host／第二包 | 七階段逐階；原 21＋9 child；CODEX actual 另帳；第二包 own case／consumer | `HOST_ABI_DRIFT`、`HOST_PENDING`、`REQUIRED_CHILD_MISSING`、`SERVED_UNVERIFIED` |
| Q7 安全／OFF | 根限／strict／secret／cold OFF／ON／SoD／recovery | `PATH_ESCAPE`、`SECRET_OR_ESCAPE`、`FALSE_AUTHORITY`、`FALSE_INDEPENDENT`、`RECOVERY_KIND_MISMATCH`、`POLICY_EPOCH_FABRICATED` |
| Q8 Consumer／W2 minimal | fresh process 讀 verified bytes；W2 selected WO／typed missing／next；不做 protected effect；W2 `--scope W2-NF-01` | `CONSUMER_UNVERIFIED`、`PINS_MISSING`、`BYTES_MISMATCH`、`PACK_PIN_MISMATCH`、`SCHEMA_UNSUPPORTED` |
---

## 2｜B｜Realization（actual entry、observer、robustness）

### 2.1 同入口 POS／NEG 規則

1. 每個 predicate 以**同一入口、同一 candidate、同一 Oracle／fixture、同一 scope**跑 POS；negative 只改一個變量。
2. 若早期 guard 遮蔽目標，先以合法 positive 證明可達，不降 guard。
3. positive observer 必須看到「合法被允許的行為」，才可宣 zero-forbidden；沒有 output 不等於沒有 read／call／write。
4. `FAIL`／`UNKNOWN` 不以 `PASS` 代替；crash／timeout 記 `ERROR` 或 `UNKNOWN`。
5. 原 FirstFail token 若已凍結，必用原 token；更寬變體只在原規格允許時。
6. 每個 POS／NEG 記 actual entry／version／argv／cwd／pid／host／exit／stdout SHA／stderr SHA；`--help` 不證 operation。

### 2.2 Observer 校準

| 操作 | 正控 | 禁止效果量測 |
|---|---|---|
| C1 consume | 合法 P8 → `consumed=true`、44 readback | receipt 未寫／source 未改／locator outside 0 |
| C2 TPM | 兩包合法契約可產；Reviewer 可讀 | subject hash 不變；無 source 寫 |
| C3 Bridge | 合法 clause 回完整 body；context 可 render | canonical before/after hash 相同；`wrote_bytes=0` |
| C4 Guide | 合法兩期 → 九鍵判定；prompt 可讀 | `permission_state=NONE_GRANTED`；無 WorkOrder |
| C5 shadow | 舊／新各自 POS；consumer 真讀 | old canonical 不變；scratch 外 0 寫 |
| C6 Host | 真 entry → served → consumed | 不跨 Host；不把 skill bytes 當 Loaded |
| C7 安全 | 合法 read/invoke 先成功；OFF 與 ON 各自成功 | secret 0、越根 0、forbidden call 0 |
| C8 Consumer | fresh process 真 parse/use | 不改 producer；不重用同一 readback |

### 2.3 Robustness（實作層，補充規格）

| 類 | 必要案例 |
|---|---|
| path | absolute／UNC／drive-relative／`..`／ADS／NTFS alias／symlink／junction／reparse／hardlink |
| encoding | 非法 UTF-8／BOM／CRLF 原樣／dup JSON key／NaN／Infinity |
| size | 8 MiB 檔／256 files／100000 lines 邊界；不得靜默截斷 |
| TOCTOU | 讀前讀後 stat／hash 漂移 → `TOCTOU_DRIFT` |
| manifest | 缺 member／多 member／bytes 不符／SHA 不符／self-hash／absolute locator |
| scope | 錯 subject／scope／host；foreign pack；舊 04／05 混用 |
| recovery | reverse patch／host compensate／UNKNOWN reconcile |
| version | 同名副本 bytes 與 04 pin 不符 → `VERSION_DRIFT`；必須用 exact pinned bytes，不靜默採 lookalike |

### 2.4 Consumer／Checker

| 角色 | 必要 |
|---|---|
| Producer | 只產 raw；不自簽 independent |
| Checker | 讀 frozen expected＋immutable raw；輸出 `candidate/oracle/raw` 三 pin；不同 session／worktree；必要時不同 principal |
| Consumer | fresh process 讀 verified bytes；輸出 action／target／used fields／digest／scope echo／timestamp；不以 hash-only 或 ACK |
| B1 | 讀 B0 immutable payload；真構造 remaining plan／typed refs；不得只準備 handoff |
| Owner | 只在五維 AND 全成立且委派有效時接受；不自簽、不預填 `accepted_at` |

### 2.5 C5 parity／rollback（具體）

| phase | 具體 |
|---|---|
| S0 freeze | Z1 05 `f00b…`／26 assets、W1F `c1f4…`、old entry／version、old LastGood；新 3+2 只 shadow |
| S1 legacy | `g3pack.verify_pack(Z1, 'f00b…')` `ok=true`；`select_work_order` 七鍵唯一命中；原 `w1_consumer` 對 @2 回 `SCHEMA_UNSUPPORTED`，改用 B0-BUILD-01 |
| S2 shadow | strict read 本包 04；00 locator 回原 body；B0-BUILD-03 projection 產 legacy-compatible payload；不改產品 ABI；`nf_reader` 不直接吃新 04 |
| S3 parity | 逐欄 crosswalk；舊／新各自 POS；單變量 wrong digest／locator／mandatory／dup／scope；同 consumer readback |
| S4 rollback | 退出 shadow；原 LastGood 原 bytes／原 entry fresh readback；不改 Current |
| S5 switch | 不在本包；Owner exact adoption 後另案 |

### 2.6 C7 cold OFF／ON（具體）

| 步驟 | 必要 |
|---|---|
| OFF | 全新 process／session；不 import／預載 Bridge；直接 Native 読原 frozen source，產出可讀結果 |
| ON | 另一獨立 process／session；經 Bridge 生成 Context；同一 frozen source 語義 |
| 比較 | 兩路各自成功；同一 consumer 對必要語義判等價；**雙敗不算 parity**；不得共吃 ON context 或環境 flag 冒 OFF |
| 觀測 | 實際 call graph／import log／canary；OFF 不得載 Bridge |
| 安全 | secret 0、越根 0、forbidden effect 0；observer 正控可見 |

### 2.7 C8 fresh consumer 與 W2 minimal（具體）

| 必要 | 內容 |
|---|---|
| B0 minimal consumer | 接收 B0 受界 candidate／契約／必要 refs；真 parse／select／use／readback；記 actual fields／entry／time／scope／identity；不要求 B1 formal 或 W1 full |
| W2 minimal | 原 Z2 `RUN-DELTA-01/W2-DELTA-01` 真七鍵；`--scope W2-NF-01`；五 seam 真使用；返回 actual selected／typed missing／next；`effect_applied=false` |
| 五 seam | `SourceRefs`、`EffectConstraints`、`ContextBundle`、`HostCapabilityLedger`、`ChangeCone`；缺失即 typed missing／next，不只 token 存在 |
| 拒絕 | stale／foreign／empty material、wrong scope、unsupported claim、fake independent、ACK／hash-only → `CONSUMER_UNVERIFIED`／`PINS_MISSING`／`BYTES_MISMATCH` |
| 禁止 | `RUN-AUTH-01`、`RUN-EFFECT-01`、protected effect、`-05/-06`、造舊 final envelope 使 receiver 綠、用預設 `W1-NF-01` 跑 W2 |

### 2.8 B0-BUILD 的驗收接口（與 01 §6 對齊）

每個 B0-BUILD 的 POS／NEG 必須在 02 的 A 層找到對應 expected／FirstFail；不得自創新 Case 或新 Oracle。B0-BUILD-07 的 13 案 runner 以原 `kind`／`first_fail`／`procedure` 為 assertion；原 `executable=false` 不改，realization 由 Case Owner 事前凍結。

---

## 3｜C｜Actual reference（只由真跑後填）

### 3.1 Actual ledger schema（空表，未執行）

| 欄 | 型 | 狀態 |
|---|---|---|
| `run_id` | string（UTC＋pid＋short hash） | `NOT_RUN` |
| `subject／scope／profile／host／principal` | string | `UNBOUND`（host／principal） |
| `candidate／preimage／LastGood` | raw SHA | 文件值已列；actual 未生 |
| `source／Oracle／CaseSet` | raw SHA | 文件值已列 |
| `op／entry／version／argv／cwd／env／timeout` | array／string | `PLANNED` |
| `exit／stdout_sha／stderr_sha` | int／SHA | `null` |
| `served_sha／consumed_sha／readback` | SHA／string | `null` |
| `POS／NEG／EDGE／SEC／control` | verdict | `NOT_RUN` |
| `forbidden_effects` | int／list | `NOT_MEASURED` |
| `Checker／Consumer` | receipt ref | `UNBOUND` |
| `C/H／B1` | ref | `NOT_CREATED` |

### 3.2 Proof matrix（Q1–Q8）

| group | original route | POS expected | NEG／EDGE／SEC | 最小 raw／consumer |
|---|---|---|---|---|
| Q1 C1 | R3-01／N11／FUO01；W0 G17 | 真 P8＋handoff＋44 checklist 同 bytes | wrong pin／byte／locator／scope／partial | receipt gate、item content、readback；W1 consumer／Checker |
| Q2 C2 | N01／FUO04/05／ACC02–04 | 兩包三 SPEC 四契約五 views；真 A+B | 缺 B／無源 hard／錯 bytes／假 authority／Reviewer 寫 subject | source→fields→raw→consumer；Finding／FirstFail／no-write |
| Q3 C3 | API-01／N02／ABI／ACC07/08 | 四 API 完整 body／span／三 identity；context 被用 | schema／type／missing／span／locator／path／UTF8／dup／size／lossy | inspect/explain/render/compare payload；consumer used fields；no-write |
| Q4 C4 | N03／FUO02／ACC05/06 | 兩模式／雙觸點；九鍵兩期＋verifier | 缺期／缺 verifier／caller bool／單 SHA／foreign；unknown；non-grant | 真 receipt／keys／prompt bytes／consumer action |
| Q5 C5 | ABI-01/02／R3-03/05／N11／PC04/09 | 舊／新同 consumer semantic parity；rollback | 同尾碼／缺 crosswalk／缺 effect-resume／錯 digest／dup／scope／identity-only | exact crosswalk；old/new POS；negative raw；rollback readback |
| Q6 C6 | HOST-01/02/03／R3-02／N04 | actual CODEX stage；served bytes；第二包 | cross host／skill-only／exit0／ACK | host/argv/exit/served/consume；21 vs 28 分帳 |
| Q7 C7 | SEC-01／N10／DEV-PROH／OPS-REC | 合法 read/invoke/write 正控；OFF 與 ON 各成功 | injection／no forbidden／path／secret／recovery／UNKNOWN | observer coverage／prepost／ACL／NotCovered |
| Q8 C8 | DEV-OP06／OPS-OP06／ACC10–12／N11 | active D3＋fresh consumer＋B1 minimal readback＋W2 selected WO | stale／foreign／empty／wrong scope／fake independent | raw＋Checker/Consumer receipts＋B1 consumed payload |

### 3.3 目前狀態

`B0_PRODUCT_EXECUTION=NOT_RUN`；全部 Q1–Q8 的 actual POS／NEG／Checker／Consumer 皆未跑。`assets/fixtures`／`assets/oracles` 只作 baseline，不作 observed。歷史研究讀回的 Generic B0 `PARTIAL_SCOPED`／`accepted=false` 只作現況，不作本版 credit；E02 的文件層檢查與此 C 層無關。

---

## 4｜五維 AND、claim ladder 與接受順序

| 維度 | B0 必要 | 不可由下列抵銷 |
|---|---|---|
| Outcome／Value | C1–C5 真有用輸出，且 true consumer 使用 | 文件、count、briefcheck |
| Requirements | active D1/D2/D3；原 ID／child／NEG／Exception；同號 namespace | 13/67/118/115 數量 |
| Implementation | 真 callable／seam／三 identity／full body／Guide verified pair／old-new parity＋rollback | 靜態 code／import／help／mock／雙敗 |
| Governance | 真 scope／authority／ACL／SoD／no-forbidden／UNKNOWN recovery | REQUEST、同 principal、文件批准 |
| Evidence | exact 四前／Post／semantic raw／正控／Checker／Consumer／reuse／C/H／LastGood | self-hash、summary、ACK、事後 expected |

| verdict | 條件 |
|---|---|
| `DOC_CHECK_PASS` | 只文件（本包 E02） |
| `EXECUTABLE_BOUND` | 只真可呼叫 |
| `SCOPED_B0_QUALIFIED` | 適用必要 predicate AND＋原 Checker／Consumer／authority 真成立（本輪未達） |
| `PARTIAL` | 有具名缺 |
| `NOT_ADMITTED` | 只該 effect |
| `NOT_RUN` | 未跑 |

**接受順序（不可顛倒）**：

1. 凍結 immutable payload（不含後生 final receipt）；記採納、candidate、scope／CaseSet、LastGood／preimage。
2. 原 Case Owner 核原來源／frozen 判準／realization 充分性。
3. 原 Checker 讀同一候選及受保護 expected／actual／raw；發現缺口依 PC10。
4. Fresh Consumer 從外置 exact pins 真 parse／use／readback；記 actual fields／entry／time／scope／identity。
5. 原 Owner 對同一 fixed scope／candidate／Checker／Consumer 結果接受；或本輪有效條件委派且全部前件成立。
6. 真 C/H、外置 Seal、LastGood 真重建／readback 後才 `B0 CLOSED`。

未獨立只限作者／同 principal 自驗；不宣 independent。B0 acceptance 與 B0 closeout 分帳；B1 另行。

---

## 5｜Reuse、NotCovered 與 requalification

### 5.1 可 reuse

| 歷史 evidence | 可 reuse 條件 | 本包處置 |
|---|---|---|
| 44 checklist／consume | 同 P8／handoff／scope；raw 可回 | `REUSE_CANDIDATE`；不重跑全量 |
| 12/13 W1 cases | 同 candidate／fixture／oracle／entry；raw 可回 | 個案 `REUSE_VERIFIED`；HERMES-01 仍 DEFERRED |
| 67 observed fields | 同 predicate／identity；raw 可回；非空 observed | 先回 field；空 observed 不抵 |
| W2 9 PASS＋3 NOT_ADMITTED | 只作材料；非同 W1 PASS | 不作 W1 evidence |
| 118 matrix | 只作歷史分帳 | 不重算 |

### 5.2 NotCovered（本包文件層自知）

- W1 全 67／13／118 的逐義產品 qualification。
- 其他 Host（ChatGPT Chat／Work、Hermes 三 child、FHS 3LM／Legacy）。
- W2 protected effect、W3 Challenge／FAR 全量、W4 Independent／Release。
- 13 案真 runner 與 `executable=false` 的具權 realization。
- distinct Checker／Consumer principal。
- live Windows ACL／OS sandbox／secret scan 的完整邊界。
- Z1 `SourceManifest@2` 的 Bridge／Guide／Consumer 相容層（B0-BUILD-01／02／04）。
- 本包 04 的 legacy projection（B0-BUILD-03）。
- TPM 雙向 TraceGraph（B0-BUILD-06）。
- 同名 code 副本（非 pinned）的實際行為（B0-U14）。

### 5.3 Requalification（ChangeCone）

| 變更 | 受影 |
|---|---|
| TPM parser／三欄 fallback／version | C2＋C3／C4／C8 contracts |
| Bridge BodyResolver | C3／C7／consumer |
| Guide verifier | C4／Resume／九鍵 |
| carrier／manifest | C5／reader／mandatory／rollback／consumer |
| Host／policy／authority | re-admission／SoD |
| W0 handoff／P8 | C1＋下游依賴 |
| W2 receiver／version | C8 selected／typed／seams |
| 採納 A/B | 全部受影原 ID；未受影不重跑 |

只重驗 affected＋必要共享安全；不以檔名／非受影 metadata 重跑全波。

---

## 6｜Oracle／expected 的不可變規則

1. 原 Z1／Z2 的 `oracles/*.json` 與 `fixtures/*.json` 不改 bytes；本包只 copy exact bytes，04 記 source member＋raw SHA。
2. 原 Oracle `executable=false`／`PLANNED_NOT_EXECUTED` 不改為 true；真 realization 另版、具權、Case Owner 確認。
3. 原 `expected_state`、`kind`、`first_fail`、`procedure` 不改；新 subtest 只映射，不創原 Case。
4. 不得以 observed 反推 expected；不得因測試失敗改 threshold／Oracle／fixture。
5. 不得把 final receipt hash 當同一 operation 的 admission 前件。
6. 04 manifest 的 raw SHA 不是 Candidate／Oracle／CaseSet pin；四域分開。
7. 不得用截短 SHA 作驗證；04 的 22 資產以完整 SHA 為準，非複製 4 案由 Case Owner 回原件。

---

## 7｜B0 真退出與 B1

### 7.1 B0 真退出

1. C1–C5 各自有非 mock actual command／version／host／pins／raw。
2. 必要 POS／NEG／SEC／EDGE 同入口；typed 拒、零禁止效果、正控可觀測。
3. old LastGood 可恢復；C5 parity／rollback 真 readback。
4. B0 C/H：已證／未證／剩餘／FirstFail／欠定／authority／next／claim ceiling。
5. B1 minimal 真讀 B0 輸入；不預造 live result。

B0 可 PARTIAL 而透明交付；不得以 partial 改分母或推 W1 full PASS。B0 不待 B1 full／W1 full／W2 admission。

### 7.2 B1

```text
B1_min = (R_required − V_existing − V_B0) ∪ I
```

B1 只在真 B0 C/H 後定稿；R 由原 D1 獨立建，V_existing／V_B0／I 同 key；獨立 checker 重算；首批至少一真剩餘 operation 真准入，或 Owner 明裁真空集合。不得以 Case 當 operation、以 47 LOCAL_MAP 當 credit、以 11/80/78/9 任一數字當 R。

---

## 8｜本檔的 claim ceiling

本檔只凍結 A 層與定義 B／C 的判準；它不宣任何產品 POS／NEG、不宣 B0 accepted、不宣 C/H、不宣 B1、不宣 W1 full／PH01／Release。所有 actual 由下一輪具權施工在 C 層真填；文件層檢查見 E02。