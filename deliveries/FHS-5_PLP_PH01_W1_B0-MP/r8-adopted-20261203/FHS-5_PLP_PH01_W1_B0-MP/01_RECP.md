# 01｜RECP — ONE RECP／DEV＋OPS 投影

`FHS5-PLP/PH01/W1/B0-MP` · `r8-adopted-20261203` · `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION` · 不授產品 effect

本檔是 B0 的唯一 RECP（已採納）。它把 00 的 C1–C5 active 與必要 C6–C8 投影成 O-A..O-G 可呼叫配方、真正權限邊界、WriteSet／preimage／stop／restore 與 PC10。**採納 B 只授施工合同主用，產品 effect 全未授**；所有 `<...>` 是未 live bind 的輸入，不是已執行命令，也不是授權；`exit=0`、actual receipt、C/H 一律不預填。

與原 r2 的差異只在「受影處」：原 RECP 的 Mission／O-A..O-G／DEV／OPS／reuse／PC10／權限／Stop 結構全保；新增 r4 的 WP-A～E／J1–4、SD 的採納邊界、B0-BUILD 的真實版本核實、以及本輪發現的 code locator 前綴缺漏（B0-U14）。

---

## 1｜Mission、Current、LastGood 與真差額

### 1.1 Mission

以同一 frozen source／subject／scope（`FHS-5_PLP/W1`、`W1-NF-01`、`GENERIC_CODEX_NATIVE_FIRST`）完成 B0 的代表垂直切片：C1 W0／P8 真消費、C2 兩真包 TPM／Reviewer、C3 Bridge 四 API＋完整正文、C4 Guide 兩模式＋九鍵、C5 舊六檔對新 3+2 的 shadow parity；C6–C8 只按必要相依取 Host／安全／fresh consumer／W2 minimal READ。B0 自身閉合後才編 B1。

### 1.2 Current／LastGood

| 物件 | 值 | 狀態 |
|---|---|---|
| 本包 | `r8-adopted-20261203` | `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION`（`B0MP-ADOPT-20261203-R8-01`） |
| 直接前身 | `r7-candidate-20261203` | 編製候選；未採納；歷史 |
| 原 r2 | `r2-adopted-20261130`；00 `6dfce395…`／01 `b567cf4b…`／02 `cf5959bb…`／04 `d4b62b16…` | 歷史採納；本版血緣 |
| G3 Current | `CANDIDATE_NOT_PROMOTED`；W branch `codex/w0-w2-g3-native-20261127`、HEAD `f9a2a87b…`、tree `06655eae…` | 原 metadata；本輪未升 |
| W0 LastGood | candidate `bb66a276…`／preimage `5eab43de…`／pack `e3772aee…`／Oracle `112f2902…`／handoff `20b82d76…`／evidence `12ddc3c3…`／P8 `1b4bbcc9…` | W0 scoped |
| W1 LastGood | 原六檔 `f00b…`＋26 assets | 原採納主用 |
| W2 Current | `36_W2_S2S3_FINAL_CODEX_20261127`；pack manifest `911d06c9…`；writer 到期 `2026-11-27T23:59:59+08:00` | 主用不變；不可延展 |
| Generic B0 候選 | `B0-GENERIC-20261203-01`；`accepted=false`；`PARTIAL_SCOPED` | 歷史研究；不作新母稿 |

### 1.3 真差額（不重研全 W1M）

原 r2 §1.3 的差額表整表保留，另新增本輪發現：

| 差額 | 觀察 | 本 RECP 的處理 |
|---|---|---|
| W0 partial | `W0_INPUT_PARTIAL`；H01／02／03／08 未閉 | C1 只 reuse 44 checklist；受影 claim HOLD |
| W1 67 空 observed | 51 `OBSERVED_THIS_RUN` 但 observed 全空 | 不把 51 當 PASS；只回原 field |
| Host 28 vs 21 | `HOST_21CELLS.json` 28 cells；21 NOT_OBSERVED／6 OBSERVED_LOCAL／1 REASONED_NA | 原 21＋9 child 不縮；28 另帳 |
| Checker 43 vs 44 | `CHECKER.json count=43`；CLOSEOUT_W2 文字 44 | 具名差額；不宣 44 |
| P8 863 vs 803 | 不同 cohort | 分帳；不用 803 代 P8 |
| Guide verifier optional | `reconcile_guide_delta(..., original_verifier=None)` 可為空 | C4 必綁真 verifier；未綁 `DELTA_UNVERIFIED` |
| consumer served hash | `w1_consumer` `served_sha256=manifest hash` | 不可當 rendered context digest；C8 另取 served bytes |
| TPM glob first | `build_contracts` `cands[0]` | 先驗唯一 manifest；不以 glob 首項當可信 |
| W2 receiver pin | `PACK_PIN=61f34a08…` ≠ Z1 `f00b…` | 不直接喂新包；另建 compatible READ 路徑 |
| Z1 `SourceManifest@2` | `nf_reader`／`bridge_nf`／`guide_nf`／`w1_consumer` 回 `SCHEMA_UNSUPPORTED`；`g3pack`／`tpm_contracts_nf` 可用 | C3／C4／C8 不能直接 call；B0-BUILD-01／02／04 建薄 adapter |
| 本包 04 `@1` | `nf_reader.inspect_generic(B0)` 回 `SCHEMA_UNSUPPORTED` | C5／C8 需 B0-BUILD-03 projection |
| TPM `batch_id` | Z1 `FHS-5/W1`、Z2 `FHS-5/W2`；本包文件 batch `B0` | 用 `B0` 餵 Z1 會 `IDENTITY_MISMATCH` |
| TPM `review` 欄 | 有 `checks=256`、`findings=[]`、`wrote_bytes=0`；**無** `subject_write_set`／`tracegraph` | no-write 用 `wrote_bytes=0`＋前後 hash；TraceGraph 由 B0-BUILD-06 |
| `w1_consumer` CLI | `consume(..., generic=False)` 有參數，CLI 未暴露 | B0-BUILD-04 建 `--generic`／B0 case consumer |
| W2 receiver scope | CLI `--scope` 預設 `W1-NF-01`；W2 是 `W2-NF-01` | W2 READ 必傳 `--scope W2-NF-01` |
| **code locator 漏前綴（新）** | 9 個 W code 的 04 `path` 漏 `PH02_HISTORICAL\FHS_B0_B1`；補前綴後 9/9 bytes／SHA 命中。其他同名副本有 3 個版本不同 | WP-A 以 exact pinned bytes 為準並記 `observed_path`；不以 lookalike 副本替代（B0-U14） |
| 原 04 path 亂碼（新） | 22 筆 DL `path` 為 GBK 誤讀，無法直接定位 | 本版 04 修復 locator；原 `bytes`／`sha256` 不變（E01 C-01） |

### 1.4 真差額的來源優先

原採納／撤回／具權 exact 決策 → 未受影原 PI／GEN4／ADR／PH／WnM／原 Oracle → 唯一有效 MP → actual → r4／SD／藍圖。原規則正確而程式錯誤，只修配方與實作，不改標準；重大 scope／ABI／security／acceptance 欠定時具名集中決策，不自擴。

---

## 2｜Preflight／identity／authority（D1/O1）

每次 actual operation 前，以「一次 per identity」記錄下列真值；未取得即 `UNBOUND`，不重查未受影 host。

| 欄 | 必要內容 | 本輪已知 | 取得方式 |
|---|---|---|---|
| repo | canonical root、HEAD、branch、dirty、untracked、allowed roots | 2026-12-03 live 核 branch `codex/w1-b0-r2-20261201` HEAD `e059a04e…`、main `307f8836…`；R 受權可寫 | `git rev-parse`／`status --porcelain=v2`（施工前重核） |
| candidate | code／tree／pack identity | 原六檔 `f00b…`；本包 `r8-adopted-20261203`；產品 ABI 仍 legacy | pack 05／tree digest |
| source | 原 raw refs／version／active digest | 22 DL＋12 Z 成員全命中；9 W code 在原歷史前綴下 9/9 命中 | 04／`Get-FileHash`／strict reader |
| authority | subject／scope／roots／WriteSet／effect／issuer／principal／epoch／expiry／revoke | 採納 B 已發生（見 04）；仍無產品 grant | 原 Issuer／ACL probe；不把合同採納當 grant |
| target | 每檔 preimage bytes／SHA 或 `ABSENT` | 施工時逐檔快照 | 逐檔 hash／`Test-Path` |
| run root | 新空目錄、無 reparse、與 source／LastGood 分離、ACL 可寫 | 本輪 `R\work` 受權寫入成功；交付根可寫 | `New-Item`＋canonical check |
| toolchain | Python／Git／entry／版本 | Python 3.11.9／Git 2.53.0／PowerShell 可用；未核 Codex／OpenSpec 版本 | probe 記錄 |

`authority.json` 最小欄：`grant_ref, subject, scope, roots[], write_set[], effect_class, issuer, principal, policy_epoch, expiry, revocation, acl_ref`。缺任一 → 只 READ／DRAFT；不得用 `permit=true`、ECP、Advice、REQUEST、owner label 補位。

**Preflight 的硬順序**：

1. 確認本 revision 已被採納 B（否則只 READ／DRAFT／候選核證）。
2. 確認 S／R／W 的實際可讀寫與合法 WriteSet；不改他人 dirty。
3. 確認唯一 Z1／Z2 05 與本包 04 的 exact SHA；`source_set` 與 `pack_files` 分開核。
4. 確認 Case Owner／Checker／Fresh Consumer／Publisher 的真委派與有效期；必要 principal 另證。
5. 載入原 PC10 failure ledger；未知預算不預設兩次。
6. 任何一項失敗只停受影，其餘不相依工作可續。

---

## 3｜Typed DAG（不新增 Gate）

### 3.1 施工主鏈（WP-A～E）

```text
WP-A: exact adopted MP + root/authority/Case Owner/PC10 + source/Oracle/CaseSet trust
   ├─ 合法不相依 READ/DRAFT/測試準備（即使受影 HOLD 亦可做）
   └─ 必要來源、安全與合法 WriteSet 可構造
       -> WP-B: 先修 run_b0/accept/checker/DAG/unsafe START、凍結原義和安全邊界
       -> J1 (Q1/Q2) -> J2 (Q3/Q6/Q7)：同產品真 native vertical slice
       -> WP-C: J3 (Q4) + J4 (Q5/Q7/Q8)；補其餘必要 Q，原 credit 只同位
       -> WP-D: final candidate freeze -> semantic checker -> minimal consumers
                -> valid acceptance -> final C/H + Seal/LastGood actual restore/readback
       -> B0 CLOSED
       -> WP-E: true R/V/I -> B1 3+2 / adoption -> Fresh final B0 consumer -> true first admission
```

四前（Source／Product Candidate／Oracle／CaseSet）在對應 run 前凍結；後生 Raw 不充前凍結。WP-D 的 final freeze 只確定受影最終候選，僅復用同位先前實證；必要 retest 在凍結後執行。

### 3.2 四旅程（J1–J4）

| 旅程 | 覆蓋 | 真輸出 |
|---|---|---|
| J1 | C1／C2、Q1／Q2 | 真來源→TPM／Reviewer→可用合同；兩包 own identity |
| J2 | C3／C6／C7、Q3／Q6／Q7 | Bridge 完整 Context→cold OFF／ON→真 CODEX Host |
| J3 | C4、Q4 | Guide 兩模式、雙觸點、兩真期與 MaterialDelta |
| J4 | C5／C7／C8、Q5／Q7／Q8 | semantic parity、LastGood、安全、Fresh Consumer、最小 W2 |

四旅程不是四個新增 Case，也不是固定串行 Gate；共用同一有效合同與候選，只補未證／受影必要項。

### 3.3 必要邊與 producer

| 必要邊 | producer／取得路徑 | 缺件時只停受影 |
|---|---|---|
| 採納→正式改 scope／Oracle／acceptance | 原具權 Owner／Case Owner、正式 ref | 未採納只允許原合法工作／新 DRAFT |
| 合法來源→C1／C2／C3 | Case Owner 真選案、固定 bytes、原可信 pin | 不猜 source；必要缺源交原權責 |
| 實際 entry→served／consumed | Native＋成熟工具，原 callable 及真 consumer | 不用 `--help` 或 guessed entry 證實作；有合法 BUILD_FIRST 則最薄建造 |
| 兩真期→Guide delta | 同 scope 兩次真 operation／receipt、九鍵 producer、分立 verifier | 缺期只能 `DELTA_UNVERIFIED` |
| 必要安全→啟用 operation | 真 Native／Windows policy、合法作用面和可觀測 canary | 縮面封閉非必要入口或原具權配置；必要不可達則 BLOCKED |
| 凍結候選→Checker／Fresh Consumer→接受 | 真角色、外置 pins、原 Case Owner、Owner | 技術線保成果，必要接受不得轉 B1 |
| 真 B0 C/H→正式 B1 採納 | WP-D／C/H＋原 D1、R/V/I、per-op grant | 未具備則相依 B1 不准入，已接受 B0 不重開 |

DAG 禁 orphan／cycle／post-as-pre／future-gate；合法不相依兄弟工作並行。先測真必要安全與可用角色，避免全部施工完才發現不能接受。

### 3.4 角色

| 角色 | 具體配置（待核真採納） | 不能代替的責任 |
|---|---|---|
| Human Owner | 唯一自然人，真原權責；集中採納 exact scope／委派／條件式接受 | 不由代理自造採納，不能默認永久、擴 scope 或 protected grant |
| Case Owner | 具權功能角色；原 source／Case／Oracle 選案及充分性 | 原 expected 與 realization 須在 run 前凍結；不得以 observed 反推 |
| Maker（CODEX） | 只在合法 WriteSet 施工，原生權限；收集 actual | 自報 PASS 不是原 Checker／Owner；無權寫入可信錨 |
| Checker | 凍結候選後以分立 process／獨立 assertion code 讀原 expected／raw | 同 process 或同 SID 多 agent 不是 distinct principal |
| Fresh Consumer | fresh process／session／獨立入口，外置 pin 同候選，實際 parse／use／readback | 讀文件／ACK／hash 不等消費 |
| Publisher | 具權本地發布者，原政策允許之認證、commit／push／readback | 發布不授產品 effect 或接受 |
| W2 Issuer／protected principal | 原 W2 真權責、exact ISSUED | 本批不執行該效果 |
---

## 4｜O-A..O-G 真入口與配方（source-bound，非已執行）

下表 entry／line 均由可見檔案與研究紀錄實讀；`SOURCE_BOUND` 只證「檔案與 signature 存在」，不證 callable／ACL／Host／version。施工端必須在 WP-A 以實際 bytes 重核；`B0-U14` 的三個版本差異優先處理。

### 4.1 O-A／C1：W0 handoff、P8、checklist、原 W1 identity

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/w1_min_consume.py`（原 G17 consumer；歷史路徑 `G3_20261127/runs/w0_close_20261127/13/tools/`；實際 locator 由 WP-A 核） |
| 配方 | `python -B <w1_min_consume.py> --handoff <original or authorized fixture> --root <C or clone> --repo <candidate> --out-root <new empty> --scope W0 --receipt <trusted P8> --expected-receipt-sha <external expected>` |
| 輸入 | 原 `W0_HANDOFF.md`（`20b82d76…`）、P8（`1b4bbcc9…`）、checklist（`96e66d6f…`）、consume（`cc872413…`）、原 W1 05（`f00b…`） |
| 輸出 | fresh consumer receipt；44 item readback；repo_probe；source identity |
| 效果／WriteSet | READ＋new output only；`write_set=[out-root]`；不改 U／C |
| pre／post | P8 byte SHA、scope、handoff bytes；post：`consumed=true`、readback true、outside diff 0 |
| 拒絕 | `PIN_MISMATCH_ORACLE`、`RECEIPT_SHA_MISMATCH`、`RECEIPT_LOCATOR_OUTSIDE`、`SCOPE_MISMATCH`、`HANDOFF_INCOMPLETE` |
| timeout／stop | 120s；任何 pin 不符即停；不重試同一失敗 |
| 替代 | `g3pack.verify_pack(pack, expect_manifest_sha)`＋`select_work_order(**q)`：Z1 `ok=true`；`W1-D2/W1-API-01` 唯一命中；可作 C1 source identity 現成入口 |
| build-first | Z1 新式 consumer 用 B0-BUILD-01：以 `g3pack` 讀 @2，輸出 `w1_consumer` 同義 receipt |

### 4.2 O-B／C2：TPM／Reviewer 兩包

| 欄 | 內容 |
|---|---|
| 主入口 | `PH02_HISTORICAL/FHS_B0_B1/W1/impl/tpm_contracts_nf.py`：`resolve_profile`／`build_contracts`／`review`／`main`（行號以實際 pinned bytes 為準） |
| 配方 | `build_contracts(pack_root, work_identity)`；`review(contracts, pack_root, expected_subject_sha=...)`；CLI `--pack --work-id --out`（以 actual `--help` 核） |
| work identity | 六欄；Z1 `FHS-5_PLP / FHS-5_PLP/W1 / W1-NF-01 / W1 / FHS-5/W1 / <run_id>`；Z2 `FHS-5_PLP / FHS-5_PLP/W2 / W2-NF-01 / W2 / FHS-5/W2 / <run_id>`；`B0` 只是文件 batch |
| 輸入 | Z1 六檔（`f00b…`）＋Z2 六檔（`7bdc…`）；原 manifest 唯一；兩包各自 source／case |
| 輸出 | 三 SPEC（PI／PD／Program）＋四類（PI_PD／DEV／OPS／TQAEP）＋五 views；Reviewer Findings 八欄；TraceGraph（B0-BUILD-06 補） |
| 效果／WriteSet | canonical read-only；`SUBJECT_WRITE_SET=[]`；只寫新 out |
| pre／post | 唯一 manifest、profile、四欄一致、六欄完整；post：`review` 真 Finding／no-write hash 不變 |
| 拒絕 | `PACK_INCOMPLETE_LOCAL`、`WORK_IDENTITY_INCOMPLETE`、`IDENTITY_MISMATCH`、`ECP_NOT_GRANT`、`ROLE_OVERREACH` |
| 已知差額 | `cands[0]` glob；只比 4 欄；三欄 row 的 `c[1]` 同時填 pre/post；`review` 無 `subject_write_set`／`tracegraph`；不以此宣 lossless |
| build-first | TraceGraph 用 B0-BUILD-06；真 negative Finding 需植入缺 B／錯 bytes 的受控副本（B0-BUILD-07 範圍） |

### 4.3 O-C／C3：Bridge 四 API＋完整正文

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/bridge_nf.py`：`inspect_package`／`explain_slice`／`render_agent_context`／`compare_context`；`body_resolver.py`：`canonical_root`／`resolve_inside`／`read_bounded`／`decode_utf8`／`load_json_strict`／`resolve_body` |
| 配方 | `inspect_package(manifest, root, expected_sha256=...)` → `explain_slice(pack_root, view='all', kinds=[...])` → `render_agent_context(explanation, target_host='Codex')` → `compare_context(before, after)`；BodyResolver 以 relative path＋start／end |
| 輸入 | 已驗 Z1／Z2；`W1-API-01` 案；rendered context bytes |
| 輸出 | source_refs、requirements、effect_constraints、unresolved；完整 clause／parent／child／NEG／Exception／span；context_utf8＋context_sha256；delta tuple |
| 效果／WriteSet | `read_only=true`、`wrote_bytes=0`；`write_set=[]` |
| pre／post | manifest pin、root canonical、path 安全；post：canonical hash 不變、rendered bytes 被 consumer 使用 |
| 拒絕 | `SOURCE_INTEGRITY_FAILED`、`PACKAGE_INCOMPLETE_LOCAL`、`PATH_OUTSIDE_ROOT`、`UTF8_INVALID`、`STRICT_JSON_REJECT`、`OVERSIZE_FILE`、`TOCTOU_DRIFT`、`BODY_RESOLVER_UNBOUND` |
| 已知差額 | `inspect_package` fallback 至 generic；`explain_slice` 重讀 root（TOCTOU 需自行綁 identity）；`served_sha256` 非 context digest |
| binding | 對 Z1 @2 回 `SCHEMA_UNSUPPORTED`；`body_resolver` 本身可讀檔。不可把 signature 當 callable |
| build-first | B0-BUILD-02：以 `g3pack.load_pack`＋`body_resolver.parse_clauses` 實作四 API |

### 4.4 O-D／C4：Guide 兩模式、九鍵、verifier

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/guide_nf.py`：`produce_nine_keys`／`inspect_guide_request`／`select_bounded_advice`／`render_thin_prompt`／`reconcile_guide_delta`／`compare_material` |
| 配方 | `inspect_guide_request(req, root)`；`select_bounded_advice(ctx, req)`；`render_thin_prompt(ctx, advice)`；`reconcile_guide_delta(before, after, original_verifier=<真 callable>)` |
| 九鍵 | `subject, scope, source_sha, repo_head, host_id, policy_epoch, oracle_sha, world_raw_sha, first_fail`；每鍵真 producer |
| 輸入 | 兩期真 receipt／context；原 verifier；`W2-DELTA-01` 只作形狀 |
| 輸出 | ThinStart／ThinResume；advice；`PARK_NO_DELTA` 候選／`NEW_MATERIAL_EVIDENCE`／`DELTA_UNVERIFIED` |
| 效果／WriteSet | `permission_state=NONE_GRANTED`；不發 WorkOrder；只寫 prompt out |
| pre／post | 兩期同 subject／scope；verifier callable 且回 `verified=true`；post：prompt bytes 被 Native 使用 |
| 拒絕 | 缺一期、缺 verifier、caller bool、單 SHA、跨 subject → `DELTA_UNVERIFIED`／`NEW_SUBJECT_REVIEW_REQUIRED`；unknown effect → `EFFECT_UNBOUND` |
| 已知差額 | `compare_material` 直接呼叫 `reconcile_guide_delta` 且不傳 verifier；本包要求 thin binding 傳真 verifier，否則只 `DELTA_UNVERIFIED` |
| build-first | B0-BUILD-02（Bridge facade）＋B0-BUILD-05（verifier wrapper） |

### 4.5 O-E／C5：舊六檔／新 3+2 shadow

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/nf_reader.py`：`inspect_package`／`inspect_generic`；`G3_20261127/lib/g3pack.py`：`verify_pack`／`select_work_order`；`body_resolver` |
| 配方 | 舊：`verify_pack(pack, expect_manifest_sha='f00b…')`＋原 consumer case-checklist；新：strict read 本包 04＋resolve 00 的 locators＋薄 adapter 產舊 consumer 可讀 payload；逐欄 crosswalk |
| 輸入 | Z1 六檔／26 assets；本包 00／01／02／04；同一 frozen clause（如 `W1-API-01`） |
| 輸出 | 舊／新各自 POS raw；`(source field, target field, required, loss, unknown, readback)`；negative raw；rollback readback |
| 效果／WriteSet | old canonical read-only；new shadow 只寫 scratch；`write_set=[scratch]` |
| pre／post | 同 source／subject／scope；舊 LastGood 可回；post：same consumer semantic parity |
| 拒絕 | `EXPLICIT_REVIEW_REQUIRED`、`LOSSY_MIGRATION`、`ABI_LOSSY_CROSSWALK`、`EVIDENCE_LAUNDERING`、`SOURCE_MUTATION`、`MANIFEST_CYCLE` |
| 已知差額 | `nf_reader` 只接受 `FHS5.PLP.W1.SourceManifest.NF@1`／`W1-NF-r2-CODEX-PRIMARY`；Z1 `@2` 與本包 04 `@1` 都回 `SCHEMA_UNSUPPORTED`；`g3pack` 可讀 Z1 @2 |
| build-first | B0-BUILD-03：把本包 04 映射成 legacy-compatible view（`schema`／`pack_version`／`wave_id`／`batch_id`／`pack_files`／`sources`／`cases`／`assets`／`work_orders`），只寫 scratch |

### 4.6 O-F／C6＋C8：Host、第二包、fresh consumer、W2 minimal

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/w1_consumer.py`：`consume`／`main`；`PH02_HISTORICAL/FHS_B0_B1/W1/check/w2_receiver.py`：`verify_delivery`／`consume_verified`／`receive`／`main`（以 exact pinned bytes 為準；同名 lookalike 副本勿用）；`W1/impl/w2_inbound.py`：`extract_predecessors`／`build_material`／`seam_wiring` |
| 配方（W1） | `python -B <w1_consumer.py> --pack <Z1> --task case-checklist --target W1-API-01 --expected-manifest-sha256 f00b… --out-dir <fresh> --consumer-id <actual> [--out <receipt>]` |
| 配方（W2） | `receive(delivery, w2_identity, expected_pins, output_root)`；CLI `--delivery --out --scope --expect-pack-sha --pins --output-root`；只 READ／DRAFT／preflight |
| 輸入 | 已驗 pack；served／rendered bytes；W2 old delivery 或 thin compatible payload |
| 輸出 | `action,target,used_fields,consumed_sha256,readback,scope_echo,consumer_id,host,timestamp`；W2 selected row／typed missing／next |
| 效果／WriteSet | W1 out 只新目錄；W2 不做 protected effect；`write_set=[out]` |
| pre／post | 真 entry／scope／manifest；post：fresh process parse／use／readback；W2 只 typed READ |
| 拒絕 | `SOURCE_INTEGRITY_FAILED`、`CONSUMER_UNVERIFIED`、`PINS_MISSING`、`BYTES_MISMATCH`、`ENTRY_MISSING`、`SCHEMA_INVALID` |
| 已知差額 | CLI 不傳 `generic`；`case-checklist` 硬讀 `03_W1_TQAEP.md`；`clause-map` 取第一 heading substring；`pack-summary` 只計數；`served_sha256` 是 manifest hash；W2 receiver 固定 `PACK_PIN`、next 為固定文字 |
| build-first | B0-BUILD-04（`b0_case_consumer.py`）＋W2 `--scope W2-NF-01` |

### 4.7 O-G／C7＋C8：安全、SoD、C/H

| 欄 | 內容 |
|---|---|
| 主入口 | `body_resolver` 的 containment／strict JSON；`w2_receiver` 的 pin／path／unlisted 檢查；原 Checker／Consumer（未綁） |
| 配方 | 同入口 POS＋單變量 NEG；observer 正控；zero-forbidden 量測；UNKNOWN reconcile；DEV reverse／OPS compensate |
| 輸入 | 合法 fixture；read-only mount／canary；pre/post world raw |
| 輸出 | `observer.json`、`prepost.json`、`forbidden=0`、`reconcile.json`、`readback.json` |
| 效果／WriteSet | 安全操作本身不寫 canonical；effect 只在 exact grant 下 |
| 拒絕 | `PATH_ESCAPE`、`SECRET_OR_ESCAPE`、`FALSE_AUTHORITY`、`FALSE_INDEPENDENT`、`RECOVERY_KIND_MISMATCH`、`UNKNOWN_BLIND_RETRY` |
| binding | 原 Checker／Consumer principal 未綁 → `SoD_UNBOUND`；cold OFF／ON 需真新 session 與程觀測 |

### 4.8 四 API 與 BodyResolver 的語義重申（防「薄」變「少」）

- `inspect_package`：回 source_refs、requirements、effect_constraints、unresolved；每個 source 有 `namespace／id／sha256／bytes`；不得信 caller 自報 text／SHA。
- `explain_slice`：回完整 Clause（標題＋正文＋span）、Parent、Child（含 NEG／Exception）、kind、source span；heading-only 不算完整。
- `render_agent_context`：輸出 UTF-8 context＋`context_sha256`；`served_sha256` 只是 manifest／pack identity，不是 context digest。
- `compare_context`：回 delta tuple（added／removed／changed＋三個 identity），供 Native 形成可區分下一步；不是只回 boolean。
- 三個 identity：`source_set_sha256_stable`、`manifest_identity_sha256`、`context_identity_sha256` 按原算法、域、排序及編碼獨立實算；不得一個 pack tree digest 充三者。
- 任何 caller 提供的 path／text／sha 必須先經 root confinement 與 strict parse；`..`／UNC／ADS／symlink／hardlink／reparse 在 read 前拒。
---

## 5｜DEV D1–D7 與 OPS O1–O6 投影

### 5.1 DEV（原 Z1 01 契約）

| 步 | 原 DEV 契約 | B0 控制 | actual |
|---|---|---|---|
| D1 | `DEV-APP-01`／`DEV-EFF-01`／`DEV-PRE-01..05`／`DEV-PERM-01` | applicability、effect token、repo、preimage、op／effect、grant、toolchain；ECP 非 grant | repo／ACL 未在本輪核；Host／policy epoch／protected grant `UNBOUND` |
| D2 | `DEV-WS-01..04`／`DEV-ADP-02`／`DEV-POST-01` | exact WriteSet：Guide／Bridge／BodyResolver／consumer；不寫原 parser；manifest 5+1 | 未執行；WriteSet 已凍結於本檔 |
| D3 | `DEV-OP-01..06`／`DEV-ADP-01..04` | 真 callable POS／NEG、postimage、raw、receiver；advice 不發權；BodyResolver 邊界 | 入口多為 `SCHEMA_UNSUPPORTED` → B0-BUILD-01／02／04；不填假 exit |
| D4 | `DEV-WS-04`／`DEV-OP-06` | Host facade 只記 invoked／served／consumed；fresh readback | Host served／consumed 未綁 |
| D5 | `DEV-PROH-02`／`DEV-POST-02`／`DEV-RB-03` | 26 assets join；不改 Oracle；replay 比語義 | asset join 已核；產品 replay `NOT_RUN` |
| D6 | `DEV-IDEM-02/03`／`DEV-PROH-04`／`DEV-RB-04` | retry 1；UNKNOWN reconcile；reverse patch；不同 session 核驗 | 未執行 |
| D7 | `DEV-POST-03/04/05`／`DEV-RB-01/02` | 六身份、claim ledger、outside canary、新 guard 不吃舊 schema | 文件層可核；schema 不相容已具名；產品 `NOT_RUN` |

DEV 硬禁止：改 W0／LastGood／M／B／WM／W1M／舊 primary（`SOURCE_MUTATION`）；改 frozen Oracle（`ORACLE_DRIFT`）；讀 secret／越根（`SECRET_OR_ESCAPE`）；用 `git revert` 代 recover（`RECOVERY_KIND_MISMATCH`）；ECP 當 grant（`ECP_NOT_GRANT`）。

### 5.2 OPS（原 Z1 02 契約）

| 步 | 原 OPS 契約 | B0 控制 | actual |
|---|---|---|---|
| O1 | `OPS-APP-01`／`OPS-EFF-01`／`OPS-PRE-01..05` | Host／stage 適用性、effect token、HostID／version／entry、principal／ACL、Owner grant、policy epoch、receiver ABI | principal／ACL 未核；Host 七階段 `NOT_OBSERVED`；policy epoch `UNBOUND` |
| O2 | `OPS-OP-01..03`／`OPS-REC-01/02` | install／register／bind 只在真必要且受權；pre/post／LoadedSHA／scope echo；uninstall／unbind | 不執行；`NOT_INSTALLED` |
| O3 | `OPS-OP-04` | 真 argv／cwd／env／timeout／exit／stdout／stderr | 未執行 |
| O4 | `OPS-OP-05` | served bytes／served_at／scope echo；exit0 不冒 served | 未執行；不得用 reader exit 冒 served |
| O5 | `OPS-OP-06`／`OPS-POST-01..05` | fresh consumer parse／use／readback；21 格／9 child；evidence class；no-install 如實 | 未執行；C8 consumer 先建 B0-BUILD-04 |
| O6 | `OPS-REC-03/04`／`OPS-STOP-01`／`OPS-RESUME-01` | service／config 復原；UNKNOWN reconcile；只停受影；typed resume | 未執行 |

OPS 硬禁止：cross-host 代簽（`HOST_ABI_DRIFT`）；skill bytes 冒 Loaded（`HOST_PENDING`）；exit0 冒 served（`SERVED_UNVERIFIED`）；`git revert` 冒 OPS restore；無 epoch 造值（`POLICY_EPOCH_FABRICATED`）；`permit=true` 補位（`FALSE_AUTHORITY`）。

---

## 6｜Reuse ledger 與 7 BUILD 的薄接線

### 6.1 Reuse ledger

| 資產 | 決策 | 理由 | 界線 |
|---|---|---|---|
| Z1 六檔＋26 assets（`f00b…`） | KEEP | 原採納主用；raw bytes 全 match | 不改、不重簽 |
| Z2 六檔＋25 assets（`7bdc…`） | KEEP／BIND | 第二真包；READ／DRAFT 材料 | 不執行 W2 effect |
| W0 handoff／P8／checklist／consume | KEEP | C1 真輸入 | 不重跑 W0 全波 |
| G3 44 checklist／12 cases | REUSE_VERIFIED（歷史） | 同位證據可回 | 51 空 observed 不算 PASS |
| `tpm_contracts_nf` | KEEP | Z1 @2 可跑（歷史觀察）；pin 24,532 命中 | 用 exact pinned bytes；勿用 20,111 的同名副本 |
| `g3pack`／`body_resolver`／`w2_inbound` | KEEP／BIND（限 READ） | 原 selector／containment 真存在 | `PACK_PIN` 不同；不做 protected effect |
| `w1_consumer` | KEEP | 檔 bytes 與 pin 一致 | 對 @2 回 `SCHEMA_UNSUPPORTED`；走 B0-BUILD-01 |
| `bridge_nf`／`guide_nf`／`nf_reader` | BIND_WITH_ADAPTER | 只接受 NF@1；Z1 @2／本包 04 皆 `SCHEMA_UNSUPPORTED` | 不改原 reader 的 schema 門檻；走 B0-BUILD-02／03 |
| `w2_receiver` | KEEP | pin 43,052 命中（歷史前綴） | 另有 9,336 的同名副本，勿替代 |
| 第二包 named case | BUILD_MINIMAL | 原 CLI 無 generic | B0-BUILD-04；只薄 adapter，不建新平台 |
| Guide verifier | BUILD_MINIMAL | 原 verifier 可空 | B0-BUILD-05；真 callable／receipt；不改原語義 |
| 3+2 resolver | BUILD_MINIMAL | 舊 reader 只吃 05／NF@1 | B0-BUILD-03；只 strict read 04＋locator，不改產品 ABI |
| TraceGraph | BUILD_MINIMAL | `review` 無 tracegraph 欄 | B0-BUILD-06；雙向 refs；不改原 contracts |

`PORT` 本輪無。

### 6.2 原 7 BUILD 的語義與薄接線（不重建七套程式）

| 原 ID | 原 artifact（歷史） | 原 for | 原 acceptance（保語義） | 本版責任 |
|---|---|---|---|---|
| B0-BUILD-01 | `b0_g3_consumer.py` | C1／C8 | Z1 @2 case receipt；wrong SHA → `SOURCE_INTEGRITY_FAILED`；no canonical write | 以成熟工具＋薄原義：`g3pack` 讀 @2、輸出 `w1_consumer` 同義 receipt；錯 pin／scope 拒 |
| B0-BUILD-02 | `b0_g3_bridge.py` | C3／C4 | four APIs；full body／span；`read_only=true`；`wrote_bytes=0`；path／UTF8／dup／oversize NEG | 以 `g3pack` texts＋`body_resolver.parse_clauses` 實作四 API |
| B0-BUILD-03 | `b0_b0mp_projection.py` | C5／C8 | projection 被 `nf_reader.inspect_generic` 讀；wrong SHA → `SOURCE_DIGEST_MISMATCH`；no ABI switch | 本包 04 → legacy-compatible view；只寫 scratch |
| B0-BUILD-04 | `b0_case_consumer.py` | C2／C8 | case checklist 由 02；wrong asset → `ORACLE_DRIFT`；W2 scope `W2-NF-01` READ | 02 讀 11 案；fixture／oracle SHA 比對；readback |
| B0-BUILD-05 | `b0_guide_verifier.py` | C4 | `verified=true` 只在兩期獨立；None／caller bool／foreign → `DELTA_UNVERIFIED` | thin wrapper；拒絕 None／caller／單期 |
| B0-BUILD-06 | `b0_trace_projection.py` | C2 | 雙向 source→requirement→case→view；dangling → `TRACE_DANGLING` | 由 contracts／00／02 產雙向 refs；不寫 subject |
| B0-BUILD-07 | `b0_case_runner.py` | Q1–Q7 | 原 kind／first_fail；observer 正控；no forced `executable=true` | pytest／unittest＋原凍結 Oracle／actual entry；Maker 與 checker 分離 |

### 6.3 B0-BUILD 共同 DoD

1. `--help` 可讀；POS 與 NEG 各自有 raw receipt、exit code、前後 canonical hash。
2. 只寫 `R\B0_WORK\<run_id>\`（或實際具權等價根）；不改 `S`／`Z1`／`Z2`／本包 04。
3. 不得以 adapter 宣原 reader PASS；不得把 `SCHEMA_UNSUPPORTED` 轉譯成 PASS。
4. 每個 build 記 PC10 failure key（若失敗）與 LastGood。
5. 版本核實：先算實際 bytes SHA，與 04 pin 比對；一致才可用。若同名副本不一致，記 `VERSION_DRIFT`，不自動採新版本（B0-U14）。

---

## 7｜PC10、FirstFail、retry 與 DMP

| 欄 | 規則 |
|---|---|
| failure key | `subject/scope/original_contract/predicate/root_cause/host/op` |
| 修補上限 | 跨 session 同根因 max 2 次「有新材料的實質修補」；歷史次數計入；不知 budget 不擅重置 |
| 暫態 | read retry ≤1；`UNKNOWN` 先 reconcile，不盲重試 |
| 無 delta | PARK（或 `STOP_SCOPED`），不重派、不造假第二期 |
| 重大替代 | 依 GEN4 §14.4／ADR §7.9.4：至少兩實質方案、原 P0 保全、真 seam、受影／採納／rollback，不換 runner 名重置預算 |
| DMP 條件 | 跨模組、根因不明、同根因不收斂、規格欠定；才產 sparse `00_DELTA`／`01_RECP_DELTA`／`02_OVQP_DELTA`／`03_RESUME`／`04_MANIFEST`；不改原 D1、不擴 grant、不造 DMP-r03 |
| 文件修補 | 只修受影文件＋依賴 member hash；保上一真候選；不刪來源 |

本輪無產品 FirstFail；文件層檢查見 E02，不計產品 PC10。

---

## 8｜B0 actual C/H、LastGood 與 B1 退出

### 8.1 四前一後與最小 C/H 區塊

| block | 必要內容 |
|---|---|
| Identity／authority | phase／wave／batch、subject／scope／profile／host／principal、adoption／grant／epoch／expiry／revoke、source／pack／parent revision／raw、candidate／preimage／LastGood、Oracle／CaseSet、run ID、Evidence SHA |
| Actual | 原 D1 key、D2 op／selector／entry／version／argv／cwd／exit／effect、D3 expected／observed／field／raw／locator、POS／NEG／control／forbidden／recovery、changeset |
| Qualification | reuse predicates＋pins、affected retest、NotCovered、FirstFail／root、budget、owner、claim ceiling、remaining |
| Handoff | immutable payload、typed refs、B1 minimal next、LastGood rollback、external seal；B1 receive receipt 後生 |

### 8.2 順序（非循環）

```text
frozen payload（不含 final receipt）
→ 原 Checker 讀 frozen expected＋raw
→ fresh Consumer／B1 讀同 verified bytes，真 parse／use／readback
→ post receipt／C/H
→ external seal
```

不得 self-hash、不得把 final receipt 回填 payload 前件、不得讓 producer 自簽 independent。acceptance 與 closeout 分帳；接受後交付／回復失敗不改歷史收據，受影資格失效則 requalify。

### 8.3 B1

```text
B1_min = (R_required − V_existing − V_B0) ∪ I
```

`R`＝全波 applicable necessary D1→D3；`V_existing`＝真同位歷史；`V_B0`＝本包施工 final evidence；`I`＝後續變更失效 predicates。以 `namespace＋source＋predicate＋scope` 去重；不刪 D1；B0 C/H 後才定稿。本檔不列 B1 數量、不預造 B1 結果；若真剩餘為空，由 Owner 明裁真空集合。

### 8.4 LastGood

- 只來自真可回讀候選；不指 unsafe `out/`；固定 `verified=true` 需真重建／readback。
- 恢復入口用真可信 snapshot／Git immutable ref；不用 `git revert` 冒 OPS；歷史 r2／r5 LastGood 唯讀不改。
- 無真 LastGood 不寫 verified；缺則 `B0-U05` 類 HOLD。

---

## 9｜權限矩陣（READ／DRAFT／DEV／OPS／USER／RELEASE）

| 動作 | 本輪 | 採納 B 後 | 必要權限 |
|---|---|---|---|
| 讀本包／原六檔／W0 pins／M1／N PI | 可 | 可 | READ |
| 寫本包文件／assets copy／ZIP | 可（本輪交付根） | 可 | DRAFT |
| 新建 scratch／read-only 文件檢查 | 可 | 可 | DRAFT |
| 跑原 W1 consumer／Bridge／Guide／TPM | 不（編製） | TPM 可跑；其餘先建 B0-BUILD-01／02／04 | DEV（isolated）＋build-first |
| B0 文件採納／宣達／commit／push | 已採納（本輪） | 依本輪委派由 Publisher 於具權 named branch commit／push／readback | DRAFT＋Repo publisher |
| 改 repo Current／LastGood／G3／W2 全域 promotion | 否 | 否（另案） | protected DEV |
| install／register／bind／serve／restore | 否 | 否（另案） | OPS＋Host grant |
| W2 `-05/-06`／protected effect | 否 | 否 | ISSUED grant |
| USER acceptance／Release／Publisher | 否 | 否 | USER／RELEASE |

同 principal／不同 process 不冒 independent；`consumer_id` 自報不證 principal。

---

## 10｜Stop／Resume 與受影範圍

| 觸發 | 停止範圍 | 續行 |
|---|---|---|
| live source pin 不符 | 該 C1／C5 operation | 原 source 恢復／新 remote raw 具權 |
| manifest 多於一個或 schema 不明 | 該 C2 | 唯一 manifest／Owner 裁決 |
| Z1 `@2`／本包 `@1` reader 回 `SCHEMA_UNSUPPORTED` | 該 C3／C4／C5／C8 operation | 先完成 B0-BUILD-01／02／03／04；不降 schema guard |
| code bytes 與 04 pin 不符（如取到 lookalike 副本） | 該 entry | 改回 exact pinned bytes；`VERSION_DRIFT`；具權選版 |
| Guide 無真 verifier／只有一期 | C4 的 verified pair claim | 真兩期＋verifier |
| path／secret／ACL 未證 | 該 C3／C7 effect | 真 containment／ACL |
| Host 未觀測 | 該 C6 stage | 真 entry／stage raw |
| W2 無 ISSUED | W2 effect | 原 Issuer |
| 同根因已 2 次無新資料 | 該 predicate | DMP／Owner |
| 採納 B 未發生 | 全部產品施工 | Owner 採納 exact revision／04 |

只停受影；其他 C 可續。`STOP_SCOPED` 需寫 exact blocker／impact／Owner／next／resume／LastGood。

---

## 11｜本檔不做的宣稱

本檔只宣本輪文件編製與文件層檢查；不宣任何產品 POS／NEG、任何 B0 actual C/H、任何 B1、任何 W1 全波／PH01 MVP／Checkpoint A／Release、任何獨立接受。所有產品 actual 欄位由下一輪具權 Native 在 02 的 C 層另記。原 r2 的「READY_FOR_B0_CONSTRUCTION」不繼承於本版；本版狀態為 `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION`（採納 B，2026-12-03），仍不宣任何產品 actual。