# 01｜RECP — ONE RECP／DEV＋OPS 投影

`FHS5-PLP/PH01/W1/B0-MP` · `r2-adopted-20261130` · `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION` · 不授產品 effect

本檔是 B0 的唯一 RECP。它把 00 的 C1–C5 active 與必要 C6–C8 投影成 O-A..O-G 的可呼叫配方、真正權限邊界、write-set／preimage／stop／restore 與 PC10。本輪已把 B0 文件採納為施工合同主用，但**產品 effect 仍未授**；所有 `<...>` 是未 live bind 的輸入，不是已執行命令，也不是授權；`exit=0`、actual receipt、C/H 一律不預填。

---

## 1｜Mission、Current、LastGood 與真差額

### 1.1 Mission

以同一 frozen source／subject／scope（`FHS-5_PLP/W1`、`W1-NF-01`、`GENERIC_CODEX_NATIVE_FIRST`）完成 B0 的代表垂直切片：C1 W0／P8 真消費、C2 兩真包 TPM／Reviewer、C3 Bridge 四 API＋BodyResolver、C4 Guide 兩模式＋九鍵、C5 舊六檔對新 3+2 的 shadow parity；C6–C8 只按必要相依取 Host／安全／fresh consumer／W2 minimal READ。

### 1.2 Current／LastGood（來源實讀）

| 物件 | 值 | 狀態 |
|---|---|---|
| G3 Current | `CANDIDATE_NOT_PROMOTED`；W branch `codex/w0-w2-g3-native-20261127`、HEAD `f9a2a87b…`、tree `06655eae…`；W0 `W0_DONE 44/44 (scoped)`；W1 `SCOPED_PARTIAL 12/13; ECP 51 observed/10 NOT_ADMITTED`；W2/W3 `NOT_ADMITTED` | 原 metadata 保留；本輪未升 G3 |
| W2 Current | `36_W2_S2S3_FINAL_CODEX_20261127`；pack manifest `911d06c9…`；writer 到期 `2026-11-27T23:59:59+08:00` | 主用不變；不可延展 |
| W0 LastGood | candidate `bb66a276…`／preimage `5eab43de…`／pack `e3772aee…`／Oracle `112f2902…`／handoff `20b82d76…`／evidence `12ddc3c3…`／P8 `1b4bbcc9…` | W0 scoped |
| W1 LastGood | 原六檔 `f00b…`＋26 assets；12 PASS＋HERMES-01 DEFERRED（歷史） | 原採納主用 |
| 本包 | `r2-adopted-20261130`；B0 施工合同主用；產品 ABI 仍 legacy | `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION` |

### 1.3 真差額（不重研全 W1M）

| 差額 | 觀察 | 本 RECP 的處理 |
|---|---|---|
| W0 partial | `W0_INPUT_PARTIAL`；H01/02/03/08 未閉 | C1 只 reuse 44 checklist；受影 claim HOLD |
| W1 67 空 observed | 51 `OBSERVED_THIS_RUN` 但 observed 全空；57 列空 | 不把 51 當 51 PASS；只回原 field |
| Host 28 vs 21 | `HOST_21CELLS.json` 28 cells；21 NOT_OBSERVED／6 OBSERVED_LOCAL／1 REASONED_NA | 原 21＋9 child 不縮；28 另帳 |
| Checker 43 vs 44 | `CHECKER.json count=43`；CLOSEOUT_W2 文字 44 | 具名差額；不宣 44 |
| P8 863 vs 803 | 不同 cohort | 分帳；不用 803 代 P8 |
| Guide verifier optional | `reconcile_guide_delta(..., original_verifier=None)`；`compare_material` 不傳 | C4 必綁真 verifier；未綁 `DELTA_UNVERIFIED` |
| consumer served hash | `w1_consumer` `served_sha256=manifest hash` | 不可當 rendered context digest；C8 另取 served bytes |
| TPM glob first | `build_contracts` `cands[0]` | 先驗唯一 manifest；不以 glob 首項當可信 |
| W2 receiver pin | `PACK_PIN=61f34a08…` ≠ Z1 `f00b…` | 不直接喂新包；另建 compatible READ 路徑 |
| Repo git probe | R `HEAD=60fdfd11…`／branch `codex/s1-…`；W `HEAD=f9a2a87b…`／tree `06655eae…`／branch `codex/w0-w2-g3-native-20261127`；W dirty 1 untracked `agents/`；remote main `c2d8084…` | `REPO_BOUND`；不改 dirty |
| Z1 `SourceManifest@2` | `nf_reader`／`bridge_nf`／`guide_nf`／`w1_consumer` 實跑回 `SCHEMA_UNSUPPORTED: FHS5.PLP.W1.SourceManifest@2`；`g3pack.verify_pack`／`tpm_contracts_nf.build_contracts` 可用 | C3／C4／C8 不能直接 call；B0-BUILD-01／02／04 建薄 adapter |
| 本包 04 `@1` | `nf_reader.inspect_generic(B0)`／`bridge_nf.inspect_package(B0)` 回 `SCHEMA_UNSUPPORTED: FHS5.PLP.PH01.W1.B0MP.SourceManifest@1` | C5／C8 需 B0-BUILD-03 projection；不直接餵舊 reader |
| TPM `batch_id` | Z1 manifest `batch_id=FHS-5/W1`、Z2 `FHS-5/W2`；本包文件 batch `B0` | 用 `B0` 餵 Z1 會 `IDENTITY_MISMATCH`；改用目標 pack 值 |
| TPM `review` 欄 | 實跑有 `checks=256`、`findings=[]`、`wrote_bytes=0`、`change_cone=[]`；**無 `subject_write_set`、無 `tracegraph`** | no-write 用 `wrote_bytes=0`＋前後 hash；TraceGraph 由 B0-BUILD-06 |
| Guide verifier | `reconcile_guide_delta(..., original_verifier=None)` 允許 None；`compare_material` 不傳 verifier | 「缺 verifier 即 `DELTA_UNVERIFIED`」不是程式自動保證；B0-BUILD-05 wrapper |
| `w1_consumer` CLI | `consume(..., generic=False)` 有參數，但 CLI 未暴露 `--generic`；`case-checklist` 硬讀 `03_W1_TQAEP.md` | B0-BUILD-04 建 `--generic`／B0 case consumer |
| W2 receiver scope | CLI `--scope` 預設 `W1-NF-01`；W2 manifest scope 是 `W2-NF-01` | W2 READ 必傳 `--scope W2-NF-01` |

---

## 2｜Preflight／identity／authority（D1/O1）

每次 actual operation 前，以「一次 per identity」記錄下列真值；未取得即 `UNBOUND`，不重查未受影 host。

| 欄 | 必要內容 | 本輪已知 | 取得方式 |
|---|---|---|---|
| repo | canonical root、HEAD、branch、dirty、untracked、allowed roots | R `HEAD=60fdfd11…`／tree `03cdbdca…`／branch `codex/s1-…`；W `HEAD=f9a2a87b…`／tree `06655eae…`／branch `codex/w0-w2-g3-native-20261127`；W dirty 1 untracked `agents/` | `git rev-parse`／`status --porcelain=v2`（本輪已跑） |
| candidate | code／tree／pack identity | 原六檔 `f00b…`；本包 `r2-adopted`；產品 ABI 仍 legacy | pack 05／tree digest |
| source | 原 raw refs／version／active digest | §3 22/22 MATCH | `Get-FileHash`／strict reader |
| authority | subject／scope／roots／write-set／effect／issuer／principal／epoch／expiry／revoke | 文件採納已授（B0 施工合同）；產品 protected effect 無 grant；principal `DESKTOP-57EO414\user`、ACL Modify inherited 已讀 | 原 Issuer／ACL probe；不把文件採納當 effect grant |
| target | 每檔 preimage bytes／SHA 或 `ABSENT` | 原五檔＋assets＋E01/E02 已快照；新交付目錄將建 | 逐檔 hash／`Test-Path` |
| run root | 新空目錄、無 reparse、與 source／LastGood 分離、ACL 可寫 | `R\deliveries\FHS-5_PLP_PH01_W1_B0-MP\r2-adopted-20261130`（本輪建） | `New-Item`＋canonical check |
| toolchain | Python／Git／entry／版本 | Python 3.11.9；Git 2.53.0.windows.1；PowerShell 7.6.9 | probe 記錄 |

`authority.json` 最小欄：`grant_ref, subject, scope, roots[], write_set[], effect_class, issuer, principal, policy_epoch, expiry, revocation, acl_ref`。缺任一 → 只 READ/DRAFT；不得用 `permit=true`、ECP、Advice、REQUEST、owner label 補位。

---

## 3｜O-A..O-G 真入口與配方（source-bound，非已執行）

下表 entry／line 均由 `W` 的實際檔案實讀；`SOURCE_BOUND` 只證「檔案與 signature 存在」，不證 callable／ACL／Host。

### 3.1 O-A／C1：W0 handoff、P8、checklist、原 W1 identity

| 欄 | 內容 |
|---|---|
| 主入口 | `W/.../G3_20261127/runs/w0_close_20261127/13/tools/w1_min_consume.py`（原 G17 consumer；歷史路徑） |
| 配方 | `python -B <w1_min_consume.py> --handoff <original or authorized fixture> --root <C or clone> --repo <candidate> --out-root <new empty> --scope W0 --receipt <trusted P8> --expected-receipt-sha <external expected>` |
| 輸入 | 原 `W0_HANDOFF.md`（`20b82d76…`）、P8（`1b4bbcc9…`）、checklist（`96e66d6f…`）、consume（`cc872413…`）、原 W1 05（`f00b…`） |
| 輸出 | fresh consumer receipt；44 item readback；repo_probe；source identity |
| 效果／write-set | READ＋new output only；`write_set=[out-root]`；不改 U／C |
| pre／post | P8 byte SHA、scope、handoff bytes；post：`consumed=true`、readback true、outside diff 0 |
| 拒絕 | `PIN_MISMATCH_ORACLE`、`RECEIPT_SHA_MISMATCH`、`RECEIPT_LOCATOR_OUTSIDE`、`SCOPE_MISMATCH`、`HANDOFF_INCOMPLETE` |
| timeout／stop | 120s；任何 pin 不符即停；不重試同一失敗 |
| binding | `w1_min_consume.py` 存在且 CLI 參數吻合；本輪未跑 W0 consume（避免重跑歷史 driver）。`w1_consumer.py` 對 Z1 @2 實跑回 `SCHEMA_UNSUPPORTED`（exit 2） |
| 替代 | 原 `g3pack.verify_pack(pack, expect_manifest_sha)`＋`select_work_order(**q)` 已實跑成功（Z1 `ok=true`；`W1-D2/W1-API-01` 唯一命中）；可作 C1 source identity 的現成入口 |
| build-first | Z1 新式 consumer 用 B0-BUILD-01（`b0_g3_consumer.py`）：以 `g3pack` 讀 @2，輸出 `w1_consumer` 同義 receipt；驗收見 §6.1 |

### 3.2 O-B／C2：TPM／Reviewer 兩包

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/tpm_contracts_nf.py`：`resolve_profile` L176、`build_contracts` L204、`review` L393、`main` L502 |
| 配方 | `build_contracts(pack_root, work_identity)`；`review(contracts, pack_root, expected_subject_sha=...)`；CLI `--pack --work-id --out`（以 actual `--help` 核） |
| work identity | 六欄 `project_id,subject_id,scope,wave_id,batch_id,work_id`；**Z1 用 `FHS-5_PLP / FHS-5_PLP/W1 / W1-NF-01 / W1 / FHS-5/W1 / <run_id>`**；Z2 用 `FHS-5_PLP / FHS-5_PLP/W2 / W2-NF-01 / W2 / FHS-5/W2 / <run_id>`；`B0` 只是文件 batch，不可當 `batch_id` |
| 輸入 | Z1 六檔（`f00b…`）＋Z2 六檔（`7bdc…`）；原 manifest 唯一；兩包各自 source／case |
| 輸出 | 三 SPEC（PI／PD／Program）＋四類（PI_PD／DEV／OPS／TQAEP）＋五 views；Reviewer Findigs 八欄；TraceGraph |
| 效果／write-set | canonical read-only；`SUBJECT_WRITE_SET=[]`；只寫新 out |
| pre／post | 唯一 manifest、profile、四欄一致、六欄完整；post：`review` 真 Finding／no-write hash 不變 |
| 拒絕 | `PACK_INCOMPLETE_LOCAL`、`WORK_IDENTITY_INCOMPLETE`、`IDENTITY_MISMATCH`、`ECP_NOT_GRANT`、`ROLE_OVERREACH` |
| 已知差額 | `cands[0]` glob；只比 4 欄；三欄 row 的 `c[1]` 同時填 pre/post（B0-R03）；`review` 無 `subject_write_set`／`tracegraph`；不以此宣 lossless |
| binding | **已實跑**：`build_contracts(Z1, FHS-5/W1 identity)` 回五 views；`review` 回 `checks=256`、`findings=[]`、`wrote_bytes=0`。Z2 同法；`B0` 當 batch_id 會 `IDENTITY_MISMATCH` |
| build-first | TraceGraph 用 B0-BUILD-06；真 negative Finding 需植入缺 B／錯 bytes 的受控副本（B0-BUILD-07 範圍） |

### 3.3 O-C／C3：Bridge 四 API＋BodyResolver

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/bridge_nf.py`：`inspect_package` L56、`explain_slice` L187、`render_agent_context` L275、`compare_context` L334；`body_resolver.py`：`canonical_root` L44、`resolve_inside` L78、`read_bounded` L102、`decode_utf8` L123、`load_json_strict` L133、`resolve_body` L274 |
| 配方 | `inspect_package(manifest, root, expected_sha256=...)` → `explain_slice(pack_root, view='all', kinds=[...])` → `render_agent_context(explanation, target_host='Codex')` → `compare_context(before, after)`；BodyResolver 以 relative path＋start／end |
| 輸入 | 已驗 Z1／Z2；`W1-API-01` 案；rendered context bytes |
| 輸出 | source_refs、requirements、effect_constraints、unresolved；完整 clause/parent/child/NEG/Exception/span；context_utf8＋context_sha256；delta tuple |
| 效果／write-set | `read_only=true`、`wrote_bytes=0`；`write_set=[]` |
| pre／post | manifest pin、root canonical、path 安全；post：canonical hash 不變、rendered bytes 被 consumer 使用 |
| 拒絕 | `SOURCE_INTEGRITY_FAILED`、`PACKAGE_INCOMPLETE_LOCAL`、`PATH_OUTSIDE_ROOT`、`UTF8_INVALID`、`STRICT_JSON_REJECT`、`OVERSIZE_FILE`、`TOCTOU_DRIFT`、`BODY_RESOLVER_UNBOUND` |
| 已知差額 | `inspect_package` fallback 至 generic；`explain_slice` 重讀 root（TOCTOU 需自行綁 identity）；`served_sha256` 非 context digest |
| binding | **實跑失敗**：`bridge_nf.inspect_package(Z1)` 回 `SCHEMA_UNSUPPORTED: FHS5.PLP.W1.SourceManifest@2`；`body_resolver` 本身可讀檔。不可把 signature 當 callable |
| build-first | B0-BUILD-02（`b0_g3_bridge.py`）：以 `g3pack.load_pack`＋`body_resolver.parse_clauses` 實作四 API；驗收見 §6.1 |

### 3.4 O-D／C4：Guide 兩模式、九鍵、verifier

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/guide_nf.py`：`produce_nine_keys` L139、`inspect_guide_request` L150、`select_bounded_advice` L215、`render_thin_prompt` L242、`reconcile_guide_delta` L274、`compare_material` L328 |
| 配方 | `inspect_guide_request(req, root)`；`select_bounded_advice(ctx, req)`；`render_thin_prompt(ctx, advice)`；`reconcile_guide_delta(before, after, original_verifier=<真 callable>)` |
| 九鍵 | `subject, scope, source_sha, repo_head, host_id, policy_epoch, oracle_sha, world_raw_sha, first_fail`；每鍵真 producer |
| 輸入 | 兩期真 receipt／context；原 verifier；`W2-DELTA-01` 只作形狀 |
| 輸出 | ThinStart／ThinResume；advice；`PARK_NO_DELTA` 候選／`NEW_MATERIAL_EVIDENCE`／`DELTA_UNVERIFIED` |
| 效果／write-set | `permission_state=NONE_GRANTED`；不發 WorkOrder；只寫 prompt out |
| pre／post | 兩期同 subject／scope；verifier callable 且回 `verified=true`；post：prompt bytes 被 Native 使用 |
| 拒絕 | 缺一期、缺 verifier、caller bool、單 SHA、跨 subject → `DELTA_UNVERIFIED`／`NEW_SUBJECT_REVIEW_REQUIRED` |
| 已知差額 | `compare_material` 直接呼叫 `reconcile_guide_delta` 且不傳 verifier（B0-R02）；本包要求 thin binding 傳真 verifier，否則只 `DELTA_UNVERIFIED` |
| binding | **實跑失敗**：`guide_nf.inspect_guide_request(..., Z1)` 回 `SCHEMA_UNSUPPORTED`（內部 `bridge_nf`）；`reconcile_guide_delta` 允許 `original_verifier=None` |
| build-first | B0-BUILD-02（Bridge facade）＋B0-BUILD-05（verifier wrapper）；驗收見 §6.1 |

### 3.5 O-E／C5：舊六檔／新 3+2 shadow

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/nf_reader.py`：`inspect_package` L181、`inspect_generic` L412；`G3_20261127/lib/g3pack.py`：`verify_pack` L141、`select_work_order` L278；`body_resolver` |
| 配方 | 舊：`verify_pack(pack, expect_manifest_sha='f00b…')`＋原 consumer case-checklist；新：strict read 本包 04＋resolve 00 的 locators＋薄 adapter 產舊 consumer 可讀 payload；逐欄 crosswalk |
| 輸入 | Z1 六檔／26 assets；本包 00/01/02/04；同一 frozen clause（如 `W1-API-01`） |
| 輸出 | 舊／新各自 POS raw；`(source field, target field, required, loss, unknown, readback)`；negative raw；rollback readback |
| 效果／write-set | old canonical read-only；new shadow 只寫 scratch；`write_set=[scratch]` |
| pre／post | 同 source／subject／scope；舊 LastGood 可回；post：same consumer semantic parity |
| 拒絕 | `EXPLICIT_REVIEW_REQUIRED`、`LOSSY_MIGRATION`、`ABI_LOSSY_CROSSWALK`、`EVIDENCE_LAUNDERING`、`SOURCE_MUTATION`、`MANIFEST_CYCLE` |
| 已知差額 | `nf_reader` 只接受 `FHS5.PLP.W1.SourceManifest.NF@1`／`W1-NF-r2-CODEX-PRIMARY`，**Z1 `@2` 與本包 04 `@1` 都回 `SCHEMA_UNSUPPORTED`**；`g3pack` 可讀 Z1 @2；新 04 需 projection |
| binding | **已實跑**：`g3pack.verify_pack(Z1/Z2)` `ok=true`；`select_work_order` 七鍵唯一命中。**`nf_reader.inspect_generic(B0)`／`inspect_package(Z1)` 皆 `SCHEMA_UNSUPPORTED`**；adapter 未建 → B0-BUILD-03 |
| build-first | B0-BUILD-03（`b0_b0mp_projection.py`）：把本包 04 映射成 legacy-compatible view（`schema`／`pack_version`／`wave_id`／`batch_id`／`pack_files`／`sources`／`cases`／`assets`／`work_orders`），只寫 scratch；驗收見 §6.1 |

### 3.6 O-F／C6＋C8：Host、第二包、fresh consumer、W2 minimal

| 欄 | 內容 |
|---|---|
| 主入口 | `W1/impl/w1_consumer.py`：`consume` L55、`main` L139；`W1/check/w2_receiver.py`：`verify_delivery` L292、`consume_verified` L544、`receive` L850、`main` L932；`W1/impl/w2_inbound.py`：`extract_predecessors` L41、`build_material` L60、`seam_wiring` L139 |
| 配方（W1） | `python -B <w1_consumer.py> --pack <Z1> --task case-checklist --target W1-API-01 --expected-manifest-sha256 f00b… --out-dir <fresh> --consumer-id <actual> [--out <receipt>]` |
| 配方（W2） | `receive(delivery, w2_identity, expected_pins, output_root)`；CLI `--delivery --out --scope --expect-pack-sha --pins --output-root`；只 READ/DRAFT/preflight |
| 輸入 | 已驗 pack；served/rendered bytes；W2 old delivery 或 thin compatible payload |
| 輸出 | `action,target,used_fields,consumed_sha256,readback,scope_echo,consumer_id,host,timestamp`；W2 selected row／typed missing／next |
| 效果／write-set | W1 out 只新目錄；W2 不做 protected effect；`write_set=[out]` |
| pre／post | 真 entry／scope／manifest；post：fresh process parse／use／readback；W2 只 typed READ |
| 拒絕 | `SOURCE_INTEGRITY_FAILED`、`CONSUMER_UNVERIFIED`、`PINS_MISSING`、`BYTES_MISMATCH`、`ENTRY_MISSING`、`SCHEMA_INVALID` |
| 已知差額 | CLI 不傳 `generic`；`case-checklist` 硬讀 `03_W1_TQAEP.md`；`clause-map` 取第一 heading substring；`pack-summary` 只計數；`served_sha256` 是 manifest hash；W2 receiver 固定 `PACK_PIN=61f34a08…`、next 為固定文字 |
| binding | **實跑失敗**：`w1_consumer.consume(Z1, case-checklist, W1-API-01, f00b…)` 回 `SCHEMA_UNSUPPORTED`（exit 2）；CLI 無 `--generic`；W2 effect `NOT_ADMITTED` |
| build-first | B0-BUILD-04（`b0_case_consumer.py`）＋W2 `--scope W2-NF-01`；驗收見 §6.1 |

### 3.7 O-G／C7＋C8：安全、SoD、C/H

| 欄 | 內容 |
|---|---|
| 主入口 | `body_resolver` 的 containment／strict JSON；`w2_receiver` 的 pin／path／unlisted 檢查；原 Checker／Consumer（未綁） |
| 配方 | 同入口 POS＋單變量 NEG；observer 正控；zero-forbidden 量測；UNKNOWN reconcile；DEV reverse／OPS compensate |
| 輸入 | 合法 fixture；read-only mount／canary；pre/post world raw |
| 輸出 | `observer.json`、`prepost.json`、`forbidden=0`、`reconcile.json`、`readback.json` |
| 效果／write-set | 安全操作本身不寫 canonical；effect 只在 exact grant 下 |
| 拒絕 | `PATH_ESCAPE`、`SECRET_OR_ESCAPE`、`FALSE_AUTHORITY`、`FALSE_INDEPENDENT`、`RECOVERY_KIND_MISMATCH`、`UNKNOWN_BLIND_RETRY` |
| binding | 原 Checker／Consumer principal 未綁 → `SoD_UNBOUND` |

---

## 4｜DEV D1–D7 投影（原義＋actual 狀態）

| 步 | 原 DEV 契約（Z1 01） | B0 控制 | actual |
|---|---|---|---|
| D1 | `DEV-APP-01`／`DEV-EFF-01`／`DEV-PRE-01..05`／`DEV-PERM-01` | applicability、effect token、repo、preimage、op/effect、grant、toolchain；ECP 非 grant | repo／ACL 已讀；Host／policy epoch／protected grant `UNBOUND` |
| D2 | `DEV-WS-01..04`／`DEV-ADP-02`／`DEV-POST-01` | exact write-set：Guide／Bridge／BodyResolver／consumer；不寫原 parser；manifest 5+1 | 未執行；write-set 已凍結於本檔 |
| D3 | `DEV-OP-01..06`／`DEV-ADP-01..04` | 真 callable POS/NEG、postimage、raw、receiver；advice 不發權；BodyResolver 邊界 | `tpm_contracts_nf` 已跑；C3／C4／C8 入口 `SCHEMA_UNSUPPORTED` → B0-BUILD-01/02/04；不填假 exit |
| D4 | `DEV-WS-04`／`DEV-OP-06` | Host facade 只記 invoked/served/consumed；fresh readback | Host served／consumed 未綁；只記 local probe |
| D5 | `DEV-PROH-02`／`DEV-POST-02`／`DEV-RB-03` | 26 assets join；不改 Oracle；replay 比語義 | asset join 已核；產品 replay `NOT_RUN` |
| D6 | `DEV-IDEM-02/03`／`DEV-PROH-04`／`DEV-RB-04` | retry 1；UNKNOWN reconcile；reverse patch；不同 session 核驗 | 未執行 |
| D7 | `DEV-POST-03/04/05`／`DEV-RB-01/02` | 六身份、claim ledger、outside canary、新 guard 不吃舊 schema | 文件層可核；schema 不相容已具名；產品 `NOT_RUN` |

DEV 硬禁止：改 W0／LastGood／M／B／WM／W1M／舊 primary（`SOURCE_MUTATION`）；改 frozen Oracle（`ORACLE_DRIFT`）；讀 secret／越根（`SECRET_OR_ESCAPE`）；用 `git revert` 代 recover（`RECOVERY_KIND_MISMATCH`）；ECP 當 grant（`ECP_NOT_GRANT`）。

---

## 5｜OPS O1–O6 投影（原義＋actual 狀態）

| 步 | 原 OPS 契約（Z1 02） | B0 控制 | actual |
|---|---|---|---|
| O1 | `OPS-APP-01`／`OPS-EFF-01`／`OPS-PRE-01..05` | Host／stage 適用性、effect token、HostID／version／entry、principal／ACL、Owner grant、policy epoch、receiver ABI | principal／ACL 已讀；Host 七階段 `NOT_OBSERVED`；policy epoch `UNBOUND` |
| O2 | `OPS-OP-01..03`／`OPS-REC-01/02` | install／register／bind 只在真必要且受權；pre/post／LoadedSHA／scope echo；uninstall／unbind | 不執行；`NOT_INSTALLED` |
| O3 | `OPS-OP-04` | 真 argv／cwd／env／timeout／exit／stdout／stderr | 未執行；本輪只跑非 protected 文件／reader smoke |
| O4 | `OPS-OP-05` | served bytes／served_at／scope echo；exit0 不冒 served | 未執行；不得用 reader exit 冒 served |
| O5 | `OPS-OP-06`／`OPS-POST-01..05` | fresh consumer parse/use/readback；21 格／9 child；evidence class；no-install 如實 | 未執行；C8 consumer 先建 B0-BUILD-04 |
| O6 | `OPS-REC-03/04`／`OPS-STOP-01`／`OPS-RESUME-01` | service／config 復原；UNKNOWN reconcile；只停受影；typed resume | 未執行 |

OPS 硬禁止：cross-host 代簽（`HOST_ABI_DRIFT`）；skill bytes 冒 Loaded（`HOST_PENDING`）；exit0 冒 served（`SERVED_UNVERIFIED`）；`git revert` 冒 OPS restore；無 epoch 造值（`POLICY_EPOCH_FABRICATED`）；`permit=true` 補位（`FALSE_AUTHORITY`）。

---

## 6｜Reuse ledger（KEEP→BIND→PORT→BUILD_MINIMAL）

| 資產 | 決策 | 理由 | 界線 |
|---|---|---|---|
| Z1 六檔＋26 assets（`f00b…`） | KEEP | 原採納主用；raw bytes 全 match | 不改、不重簽 |
| Z2 六檔＋25 assets（`7bdc…`） | KEEP／BIND | 第二真包；READ/DRAFT 材料 | 不執行 W2 effect |
| W0 handoff／P8／checklist／consume | KEEP | C1 真輸入 | 不重跑 W0 全波 |
| G3 44 checklist／12 cases | REUSE_VERIFIED（歷史） | 同位證據可回 | 51 空 observed 不算 PASS |
| `tpm_contracts_nf` | KEEP | Z1 @2 `build_contracts`／`review` 實跑成功 | 不改原 parser；`batch_id` 用 pack 值 |
| `g3pack`／`body_resolver`／`w2_receiver`／`w2_inbound` | KEEP／BIND（限 READ） | 原 selector／receiver／containment 真存在 | `PACK_PIN` 不同；不做 protected effect |
| `bridge_nf`／`guide_nf`／`nf_reader`／`w1_consumer` | BIND_WITH_ADAPTER | 只接受 NF@1；Z1 @2／本包 04 皆 `SCHEMA_UNSUPPORTED` | 不改原 reader 的 schema 門檻；走 B0-BUILD-01/02/03/04 |
| 第二包 named case | BUILD_MINIMAL | 原 CLI 無 generic | B0-BUILD-04；只薄 adapter，不建新平台 |
| Guide verifier | BUILD_MINIMAL | 原 verifier 可空 | B0-BUILD-05；真 callable／receipt；不改原語義 |
| 3+2 resolver | BUILD_MINIMAL | 舊 reader 只吃 05／NF@1 | B0-BUILD-03；只 strict read 04＋locator，不改產品 ABI |
| TraceGraph | BUILD_MINIMAL | `review` 無 tracegraph 欄 | B0-BUILD-06；雙向 refs；不改原 contracts |

`PORT` 本輪無：遠端已驗而本地缺的項目未出現；不以 PORT 繞過原採納。

### 6.1 B0-BUILD 最小開工包（本輪新增，具名可驗收）

以下不是新產品 ID，也不是新 Runtime；是本輪把「schema 不相容」轉成可開工任務的**施工前置**。所有產物寫入 `R\B0_WORK\r2-<run_id>\`，不得寫 canonical、不得改原 Oracle／05／04，不得把 adapter 冒充原 reader。

| ID | 產物（建議檔名） | 基材／入口 | 輸入 | 驗收（POS／NEG） | 停止／PC10 |
|---|---|---|---|---|---|
| B0-BUILD-01 | `b0_g3_consumer.py` | `g3pack.load_pack/verify_pack/select_work_order`；`body_resolver`；Z1 `05` | Z1 `f00b…`；`W1-API-01`；fresh out | POS：receipt `subject/scope/action/target/used_fields/consumed_sha256/readback`；NEG：錯 05 SHA → `SOURCE_INTEGRITY_FAILED`；canonical 前後 hash 不變 | 錯 SHA 即停；同根因 2 次無新資料 PARK |
| B0-BUILD-02 | `b0_g3_bridge.py` | `g3pack` texts；`body_resolver.parse_clauses/resolve_body`；`bridge_nf` output schema | Z1 `f00b…`；`W1-API-01` fixture／oracle | POS：`inspect→explain→render→compare` 四 API；完整 Clause／Parent／Child／NEG／Exception／span；`read_only=true`、`wrote_bytes=0`；NEG：`..`／UNC／ADS／symlink → `PATH_OUTSIDE_ROOT`；dup／NaN → `STRICT_JSON_REJECT`；oversize → `OVERSIZE_FILE` | 任一 canonical 寫入即 rollback＋STOP_SCOPED |
| B0-BUILD-03 | `b0_b0mp_projection.py` | 本包 `04`；`00` locator；`nf_reader.inspect_generic` 期望 schema | 本包 04＋assets；scratch | POS：projection 後 `nf_reader.inspect_generic` 回 identity／`pack_files`／`assets`；NEG：錯 member SHA → `SOURCE_DIGEST_MISMATCH`；不切 ABI | projection 只寫 scratch；不改 04 |
| B0-BUILD-04 | `b0_case_consumer.py` | `02_OVQP` 11 案；`assets/fixtures`＋`assets/oracles`；`w1_consumer` receipt schema | 本包 02＋04；`W1-API-01`；W2 `W2-AUTH-01` READ | POS：case checklist 由 02 真讀、fixture/oracle SHA 比對、readback；NEG：錯 asset → `ORACLE_DRIFT`；W2 錯 scope → `SCOPE_MISMATCH` | W2 無 ISSUED 只 READ／DRAFT |
| B0-BUILD-05 | `b0_guide_verifier.py` | `guide_nf.reconcile_guide_delta`；兩期 receipt schema | 兩期真 receipt／context；九鍵 | POS：`verified=true` 只在兩期獨立、同 subject／scope、九鍵齊；NEG：缺一期／caller bool／單 SHA／foreign → `DELTA_UNVERIFIED`；wrapper 拒絕 `None` | 不以 fixture 當兩期；不改原 guide |
| B0-BUILD-06 | `b0_trace_projection.py` | `tpm_contracts_nf` views；`00` source refs；`02` cases | Z1 contracts；source refs；case refs | POS：雙向 `source→requirement→case→view` 可回；NEG：dangling ref → `TRACE_DANGLING`；不寫 subject | 不改 contracts；只寫 scratch |
| B0-BUILD-07 | `b0_case_runner.py` | 原 13 案 fixture／oracle；Case Owner realization | 13 案；原 expected | POS／NEG 按原 kind／first_fail；observer 正控；zero-forbidden 有正控 | 原 `executable=false` 不強改 true；Case Owner 凍結 realization |

**共同 DoD**：每個 task 必須有 `--help`、POS、NEG、raw receipt、exit code、前後 canonical hash、PC10 記錄；只寫 `R\B0_WORK`；不得改 `S`／`Z1`／`Z2`／本包 04；不得以 adapter 宣原 reader PASS。

---

## 7｜PC10、FirstFail、retry 與 DMP

| 欄 | 規則 |
|---|---|
| failure key | `subject/scope/original_contract/predicate/root_cause/host/op` |
| 修補上限 | 跨 session 同根因 max 2 次「有新材料的實質修補」；歷史次數計入；不知 budget 不擅重置 |
| 暫態 | read retry ≤1；`UNKNOWN` 先 reconcile，不盲重試 |
| 無 delta | PARK（或 `STOP_SCOPED`），不重派、不造假第二期 |
| DMP 條件 | 跨模組、根因不明、同根因不收斂、規格欠定；才產 sparse `00_DELTA`／`01_RECP_DELTA`／`02_OVQP_DELTA`／`03_RESUME`／`04_MANIFEST`；不改原 D1、不擴 grant |
| 文件修補 | 只修受影文件＋依賴 member hash；保上一真候選；不刪來源 |

本輪尚未有產品 FirstFail；文件層的检查失敗見 E02，只修受影文件，不計產品 PC10。

---

## 8｜B0 actual C/H、LastGood 與 B1 退出（未執行，只定合同）

### 8.1 最小 C/H 區塊

| block | 必要內容 |
|---|---|
| Identity／authority | phase／wave／batch、subject／scope／profile／host／principal、adoption／grant／epoch／expiry／revoke、source／pack／parent revision／raw、candidate／preimage／LastGood、Oracle／CaseSet、run ID、Evidence SHA |
| Actual | 原 D1 key、D2 op／selector／entry／version／argv／cwd／exit／effect、D3 expected／observed／field／raw／locator、POS／NEG／control／forbidden／recovery、changeset |
| Qualification | reuse predicates＋pins、affected retest、NotCovered、FirstFail／root、budget、owner、claim ceiling、remaining |
| Handoff | immutable payload、typed refs、B1 minimal next、LastGood rollback、external seal；B1 receive receipt 後生 |

### 8.2 順序

```text
frozen payload（不含 final receipt）
→ 原 Checker 讀 frozen expected＋raw
→ fresh Consumer／B1 讀同 verified bytes，真 parse/use/readback
→ post receipt／C/H
→ external seal
```

不得 self-hash、不得把 final receipt 回填 payload 前件、不得讓 producer 自簽 independent。

### 8.3 B1

```text
B1_minimum = (R − V_existing − V_B0) ∪ I
```

`R`＝全波 applicable necessary D1→D3；`V_existing`＝真同位歷史；`V_B0`＝本包施工 final evidence；`I`＝後續變更失效 predicates。以 `namespace＋source＋predicate＋scope` 去重；不刪 D1；B0 C/H 後才定稿。本檔不列 B1 數量、不預造 B1 結果。

---

## 9｜權限矩陣（READ／DRAFT／DEV／OPS／USER／RELEASE）

| 動作 | 本輪 | 必要權限 |
|---|---|---|
| 讀本包／原六檔／W0 pins／M1／N PI | 可 | READ |
| 寫本包文件／assets copy／ZIP | 可（本輪交付根 `R\deliveries\...`） | DRAFT |
| 新建 scratch／read-only 文件檢查 | 可；本輪已跑 TPM／g3pack／reader smoke | DRAFT |
| 跑原 W1 consumer／Bridge／Guide／TPM | TPM 可跑；consumer／Bridge／Guide 對 Z1 @2 回 `SCHEMA_UNSUPPORTED`，先建 B0-BUILD-01/02/04 | DEV（isolated）＋build-first |
| B0 文件採納／宣達／必要 commit／push | 可（本輪 Human Owner 明示授權，限 B0 document contract） | DRAFT＋Repo publisher |
| 改 repo Current／LastGood／G3／W2 全域 promotion | 否；本輪只加 B0 adoption 記錄 | protected DEV |
| install／register／bind／serve／restore | 否 | OPS＋Host grant |
| W2 `-05/-06`／protected effect | 否 | ISSUED grant |
| USER acceptance／Release／Publisher | 否 | USER／RELEASE |

同 principal／不同 process 不冒 independent；`consumer_id` 自報不證 principal。

---

## 10｜Stop／Resume 與受影範圍

| 觸發 | 停止範圍 | 續行 |
|---|---|---|
| live source pin 不符 | 該 C1／C5 operation | 原 source 恢復／新 remote raw 具權 |
| manifest 多於一個或 schema 不明 | 該 C2 | 唯一 manifest／Owner 裁決 |
| Z1 `@2`／本包 `@1` reader 回 `SCHEMA_UNSUPPORTED` | 該 C3／C4／C5／C8 operation | 先完成 B0-BUILD-01/02/03/04；不降 schema guard |
| Guide 無真 verifier／只有一期 | C4 的 verified pair claim | 真兩期＋verifier |
| path／secret／ACL 未證 | 該 C3／C7 effect | 真 containment／ACL |
| Host 未觀測 | 該 C6 stage | 真 entry／stage raw |
| W2 無 ISSUED | W2 effect | 原 Issuer |
| 同根因已 2 次無新資料 | 該 predicate | DMP／Owner |

只停受影；其他 C 可續。`STOP_SCOPED` 需寫 exact blocker／impact／Owner／next／resume。

---

## 11｜本檔不做的宣稱

本檔只宣 E02 列出的本輪文件／reader smoke 與 B0 文件採納；不宣任何產品 POS／NEG、任何 B0 actual C/H、任何 B1、任何 W1 全波／PH01 MVP／Checkpoint A／Release、任何獨立接受。所有產品 actual 欄位由下一輪具權 Native 在 02 的 C 層另記。

