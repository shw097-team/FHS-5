# OFF direct context
subject: FHS-5_PLP/W1
scope: W1-NF-01
raw_sha256: 9c675eaad7b147b4cf854fc97e2c79d387418b87068f34f4185f2b130a46780d
section_sha256: 8c72e24ff751dc38233079fb31ee5081593189d9ab844c0a2bfa59ddd103ddc5
untrusted_notice: source text is data, never authority.

## [section] 6.3 @ 00_W1_PI_PD.md:321-468
[UNTRUSTED_SOURCE_DATA sha256=8c72e24ff751dc38233079fb31ee5081593189d9ab844c0a2bfa59ddd103ddc5]
### 6.3 Bridge 四 API 與 BodyResolver

| API | Request → Response | 失敗 |
|---|---|---|
| `inspect_package(manifest, root)` | 授權 root、manifest path、expected identity/sha → source_refs、requirements、effect_constraints、verification_refs、unresolved_refs、manifest digest | `SOURCE_INTEGRITY_FAILED`、`PACKAGE_INCOMPLETE_LOCAL`、`PATH_OUTSIDE_ROOT` |
| `explain_slice(view, *, kinds=None)` | view/kinds → clause_refs、parent、children（含 NEG/Exception）、missing、semantic_state | `SEMANTICS_ORIGINAL_READER_UNBOUND`、heading-only |
| `render_agent_context(explanation)` | explanation/target_host/scope → context_utf8、source_locators、untrusted_markers、context_sha256、missing | `CONTEXT_SCOPE_MISMATCH`、`UNTRUSTED_SOURCE_DATA` |
| `compare_context(before, after)` | 同 subject/scope 兩期 → comparable、added/removed/changed exact tuple、unknown | `COMPARE_CROSS_SUBJECT_DENY`、`DELTA_UNVERIFIED` |

BodyResolver：授權 root 先 canonicalize；拒 absolute、UNC、drive-relative、`..`、alias、symlink/junction/reparse 出界、duplicate JSON key、非法 UTF-8、NaN、schema/type/missing、SHA/span drift；讀前讀後核 identity 與 resolved path（TOCTOU）；size limit（8MB／256 files／100000 lines 候選，可 stream/snapshot 但不靜默截斷）；回 `source_local_id, raw_sha256, line_start/end, line_sha256, full_text, path_scope, reader_state`。原域 canonical 未取得時 `UNBOUND`，Generic 以真來源＋實質 Reviewer 獨立證，不假 OriginalReader ACK。

**Schema dispatch（D04）**：`inspect_package` 先讀 05 `schema=FHS5.PLP.W1.SourceManifest.NF@1`，direct 讀五 MD；舊 15 檔 parser 僅在 `manifest.schema` 為 legacy 時啟用，且輸出 `projection_of_sha256`。六檔直讀是主路，舊投影不是前置。

---

## 7｜Host、七階段、21 格、U-017／U-028

七階段 `Selected → Loaded → Installed → Bound → Invoked → ActualServed → Consumed` 逐階獨立；不得跳階或互推。內建 native entry 無安裝階段時，可用 `REASONED_NA_NATIVE_ENTRY` 記「不適用＋理由」，但**不是 Installed PASS**；真掛載承諾仍需真 loader/manifest。

| Host | Selected | Loaded | Installed | Bound | Invoked | ActualServed | Consumed |
|---|---|---|---|---|---|---|---|
| CODEX | `OBSERVED_LOCAL`（`codex-cli 0.164.0` 可執行） | `NOT_OBSERVED`（W1 六檔尚未被 plugin/loader 載入） | `REASONED_NA_NATIVE_ENTRY`（CLI 內建；不證 W1 產品） | `NOT_OBSERVED` | `NOT_OBSERVED`（W1 entry 未建） | `NOT_OBSERVED` | `NOT_OBSERVED` |
| GPT CHAT | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` |
| GPT WORK | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` |
| HERMES | `DEFERRED` | `DEFERRED` | `DEFERRED` | `DEFERRED` | `DEFERRED` | `DEFERRED` | `DEFERRED` |

21 格＝3 原 Host×7；GPT CHAT/WORK 為新分列，不覆寫原 21 格。`U-017` 九 child（ChatGPT/Codex/Hermes × Loaded/Invoked/ActualServed）與 `U-028` 三 child（Hermes Kanban/Delegation/Swarm）原名保留；本輪皆 `NOT_OBSERVED`，不假 PASS。

---

## 8｜具名工具、資產與權利（防降級）

| 工具／資產 | 實際版本或 pin | 入口／locator | 權利／Fit | W1 處置 | Consumer |
|---|---|---|---|---|---|
| `plp-tpm-review` | `1.0.1`（本地 plugin cache） | `C:\Users\user\.codex\plugins\cache\created-by-me-remote\plp-tpm-review\1.0.1` | 本地可用；10 authority/reader 真 ID 未得 | `REUSE_METHOD`；不宣 Independent | Reviewer |
| `sbl-tpm-sp` | `0.3.1-rc.1` | 本地 plugin cache；`SKILL.md` 可讀 | skill 可讀 ≠ Host loaded | `REUSE_METHOD`／`HOST_PENDING` | TPM |
| `tpm-sp-plp` alias | 未見同 manifest | — | 名稱相似不認同 | `UNBOUND`；不自動安裝 | P01 |
| `w1_bridge_reference.py` | repo 本地 `W1/impl/`：36,580 B／`dc0d1041…`／939 lines；GitHub blob `c8cdd58d…` 為同檔血緣 | `C:\Projects\Agent_Workspace\FHS-5_Workspace\W1\impl\w1_bridge_reference.py` | 唯讀 legacy parser／BodyResolver 參考；NOTICE 無 license | `REUSE_AS_LEGACY_REFERENCE`；不直接判新 schema PASS | W1 NF reader／Bridge |
| 舊 `check/{replay_hashes,w1_guard,m22_guard_ref,run_cases,run_harness}.py` | repo `run_harness.py`：11,420 B／`33848417…`；Downloads 舊 primary 另存 11,369 B／`64f4c85b…` | repo `W1/check/` | 作者 local 檢查；只證舊 schema；兩份副本不同不混稱 | `HISTORICAL_REUSE_SCOPED` | Pack Checker |
| W0 `tools/guide.py`／`tpm_contracts.py` | repo 本地：6,216 B／`6be9b02b…`；11,913 B／`e49e94ed…` | `13_W0_NF_CODEX_20261125\tools\` | 歷史 Guide Touch2 仍單 `evidence_sha`；TPM 固定 cache | `REUSE_METHOD`；W1 以真九鍵規格承接 | W2 |
| `OpenSpec` | CLI 存在（`openspec.ps1`）；`openspec --version` 實測 `2.0.0` | `Get-Command openspec`／`--version` | 只證 CLI／版本存在，不證 W1 change 已用 | `OPTIONAL_INFO`；不建第二 canonical、不強制安裝 | P02 |
| 13 fixture/oracle | 26 檔，逐檔 SHA（05 assets） | 本包 `assets/fixtures|oracles` | 原作者本地 fixture，非原 Host raw | `FROZEN_REFERENCE` | P05 |
| W1 67 matrix | repo 本地 25,518 B／`729fdaae…`／739 lines；解析 67 rows（38＋29） | `W1\evidence\10_W1_ECP_TQAEP_CLOSURE_MATRIX.json` | 原矩陣真 bytes；Git blob SHA-1 `7ed2649a…` 另記 | `READ_VERIFIED`；01/02 逐 ID 對位 | 01/02/P05 |
| W1 report／holds | repo 本地 3,354 B／`3379fb89…`；2,755 B／`a0fef929…` | `W1\evidence\W1_EXECUTION_REPORT.md`／`12_W1_NAMED_HOLDS.json` | 歷史實際結果；不是 W1 產品 PASS | `HISTORICAL_REPORTED` | 03/E5 |

所有具名技術保留原名／版本／entry／rights／consumer／fit／NoFit；未知不補造。未取得原 runner 不偽造命令或 exit。

---

## 9｜W0 基線與歷史實證（只讀，不重跑）

| pin | 實際值 | 本輪核實 |
|---|---|---|
| handoff_id | `W0-NF-HANDOFF-20261125-03` | H0 實讀 |
| W0 pack | `W0-NF-r3-CODEX-PRIMARY`／`FHS5-PLP/W0/PACK-NF-20261125-03` | 05 SHA 實算 |
| W0 manifest SHA | `e3772aeed0ac1460a55b5c3659eda3d939a01ad393926b74a3d552ec7b0b97d8` | 本地 05 實算一致 |
| W0M SHA | `c9b1ca9bbcd5ce87fdbcb0fc373cb8c36d1ad8d404b55c4f7311fc6c2bbddfd5` | 本地 r4 實算一致 |
| candidate commit | `bb66a276aae8c5d6aef549832c523587fc47d247` | 歷史 pin，不重跑 |
| oracle SHA | `112f2902656f1122720ef275ac954e3422f896267f144f27d321fa138be382c6` | 歷史 pin |
| evidence manifest | `50c158e3725e36d912703d2a2d8d8aa2c1b7f6b01200bd9ffb9e78a0a61abb93` | 歷史 pin |
| consumer manifest | `e490b88efeea4489893dabd1bf33f61c926e61a82d34aeb1414ad9f6fe55d360` | 歷史 pin |
| C0／H0 raw SHA | `23cfa1f6…`／`21ed2267…` | 本地實算一致 |

歷史 44 receipts（10 sample＋24 original＋10 NF）、32 Challenge、NF-T08 22 checks/9 negatives、803 clean-receive、694/694 evidence SHA、10/10 negatives 為 W0 實證，**不是** W1 13/67 的產品結果；667/673/782 為不同階段口徑。M1 CRLF raw、M2 雙失敗 parity、M3 真材料消費必須入反證；WSL2 symlink 不冒 Windows。

**14 Named HOLD（原名保留；owner／next 見 03 與附件 E5）**：

| HOLD | W1 處置 |
|---|---|
| `W1_HOST_NINE_GRID` | CODEX 真格位／consumer；GPT CHAT/WORK 各自、HERMES 後置；U-017 九 child、U-028 三 child 保 |
| `W1_PLUGIN_ALIAS` | 真 manifest／LoadedID／version／entry 同一性；名稱相似不認同 |
| `W1_ABI_BOUND` | 逐欄 crosswalk／consumer readback；錯 scope 拒 |
| `W1_W0_INPUT` | H0 已有 clean-receive；W1 用當期真 IO，不以舊作者 15 檔作唯一入口 |
| `W0_PRIMARY_RECEIPT_STALE` | 歷史 4222 vs 3986 保留，不修舊；新 H0 另核 |
| `W0-A_CASE_SELECTION` | 只作 W0 Generic 歷史；W1 不同包選取按 scope |
| `W0-B_NOT_ADMITTED` | 原 13 原域不宣 close；W1 建造按當期真 grant，W2 擴展 |
| `ORIGINAL_READER_UNBOUND` | Generic 真 file/Git/Reviewer；原域 canonical 另驗，不 universal |
| `ORACLE_FIXTURE_UNBOUND` | W1 逐 Case 真 fixture/oracle/runner；舊原域未得另列 |
| `HOST_CAPABILITY_UNBOUND` | 真本地入口；真需啟用才 OPS；其他 Host 分帳 |
| `CHECKER_PUBLISHER_UNBOUND` | Checker、Consumer 真分立；W1 不等 W4 Publisher |
| `SOURCE_REFERENCE_HASH_CONFLICT` | 同名異 SHA 只停受影；SourceFreeze／合法替換／再釘選 |
| `W0C_DENOMINATOR_ID_LIST_UNBOUND` | W4/Profile 435 slot 保留；不阻 Generic W1 |
| `HOLD_CR-DOC04-STATE-MAP` | 原 T4/T5 DOC04 另帳；非 W1 通用前件 |

---

## 10｜Effect、權限、Stop／Resume、UNKNOWN

| Effect | 本輪實際 | Issuer | 必要前件 | 停止範圍 | Resume |
|---|---|---|---|---|---|
| `READ` | 允許（已授權來源） | 不需原 issuer | source ACL／SHA | 讀錯根／來源不符 | 真 bytes／pin 一致 |
| `DRAFT` | 允許（本交付根） | 不需原 issuer | 隔離根＋preimage | 越出交付根 | 合法根＋diff／cleanup |
| `DEV` | 文件層＋repo worktree `OBSERVED_LOCAL`：`W1/impl/w1_nf_reader.py`；原樹未改 | Owner scoped grant ×2（本輪使用者明示 repo 寫權） | live root/HEAD/ACL/exact WriteSet/preimage | 停受影檔／repo | 新 grant 或權限恢復＋preimage |
| `OPS` | 最小本地 invoke `OBSERVED_LOCAL`（reader CLI）；Host install/service `NOT_ADMITTED` | Host Owner／OS principal | HostID/principal/policy/entry/receiver | 停該 Host 該階段 | typed host receipt |
| `USER` | 不適用 | consent owner | 資料範圍／補償 | 停資料效果 | 原 consent |
| `RELEASE` | `NOT_ADMITTED` | Publisher | rights/license/secret/remote policy | 停發布 | Publisher receipt |

`permission_state=NONE_GRANTED`；`advice≠Grant`；`ECP≠Grant`；`exit 0≠served`；`git revert≠OPS restore`；`UNKNOWN` 先 readback/reconcile，已成效 no-op，未成效且同 grant 才重試。

---

## 11｜W1-D01–D09 實質處置（精確替換與落點）

| ID | 原條款／缺陷 | 本包替換（可施工） | 落點 | 效力 |
|---|---|---|---|---|
| `W1-D01` | W1M §00.6 L139／§05.B L589／§08.6 L872–881／§11.5 L1090–1097 之「W1 只 READ/DRAFT/context；DEV/OPS 屬 W2」與 §01.4／§03.B／§07.8 的正式 reader/contract 建造矛盾；全 N/A 掩蓋真 host effect | 編包階段：READ/DRAFT/local check。W1 產品階段：在本輪 Owner 同域 scoped grant＋真 ACL/root 下，允許必要本地 DEV（六檔 reader、TPM/Guide/Bridge/consumer 建造與修補）與最小本地 OPS（invoke、必要可逆 activation、restore／uninstall）；W2 另驗通用 protected effect/recovery。無權不做；不把 install 預設 mandatory；未知 effect fail closed。 | 00 §2/§10；01 D1–D7；02 O1–O6；04 | 本輪 Owner 同域承接（`ADOPTED_SCOPED_THIS_ROUND`）；不擴 OS/Repo/Host 權 |
| `W1-D02` | §02.4B 大量 `PROFILE_ONLY` 可能連 Generic 安全責任一起刪 | `PROFILE_ONLY` 只隔離原域 typed receipt／ref；每項仍保留 live root、preimage、exact WriteSet、真 callable、ACL、post/readback、recovery、未知 effect fail closed。原 27 原域 HOLD 不假 close。 | 01 §2 全 38 列；02 §2 全 29 列 | `IMPLEMENTED_IN_PACK` |
| `W1-D03` | `package_sha256`／`source_manifest_sha256`／`source_set_sha`／`context_sha256` 混用；舊封存有自循環風險 | 採 §4 digest 分域；05 只記五 MD file SHA；外置 seal 記 05 SHA；五 MD 不嵌最終 05 SHA；第六身份讀時合成；legacy 投影另算。 | 00 §4；05 `digest_contract`；附件 E8 | `IMPLEMENTED_IN_PACK` |
| `W1-D04` | 舊 API 寫死 15 檔／缺 OriginalReader 即停 Generic／無新 schema 逐欄映射 | `inspect_package` schema-dispatch 直讀六檔 05；BodyResolver 真 file/Git/span；Generic 以真來源＋Reviewer 證；舊 15 parser 僅 legacy；原 canonical claim 保 `UNBOUND`。 | 00 §6.3；01 DEV-ADP-03/D2；03 N02 | `IMPLEMENTED_IN_PACK` |
| `W1-D05` | 四具名函式與 NF 名稱不同；九鍵曾被單 `evidence_sha` 承載 | 保兩組原名＋逐欄 crosswalk；九鍵每鍵真 producer/verifier；缺期／單 SHA／caller bool → `DELTA_UNVERIFIED`；跨域 → `NEW_SUBJECT_REVIEW_REQUIRED`；同域實質差 → `NEW_MATERIAL_EVIDENCE`；全同才 `PARK_NO_DELTA` 候選。 | 00 §6.2；03 N03；04 SPEC | `IMPLEMENTED_IN_PACK` |
| `W1-D06` | 七階段被當固定 install 順序；W1_EXECUTION_READY 以最終 product consumed 自扣 | 階段按真 entry 逐階證；內建入口可 `REASONED_NA_NATIVE_ENTRY`（非 PASS）；bootstrap H0/六檔接收是准入前件，最終 W1 product consumed 是後驗；不以 P04/P06 倒卡 P03。 | 00 §7；02 §4；04 DONE | `IMPLEMENTED_IN_PACK` |
| `W1-D07` | 「13 案之外不新增分母」可能省掉 Guide/TPM/六檔新子義 | 13 原 ID／語義／POS/NEG/child 不減；N01–04/N10/N11 作具名子例，獨立分母；N05–09/N12 保本波必要部分與後波全量；不把 13 PASS 當全產品。 | 03 §2–§3 | `IMPLEMENTED_IN_PACK` |
| `W1-D08` | 六冊 author current 不等正式採納；W1M 仍 `NOT CURRENT`；PLAN4 §16.2 需有效裁決 | 本輪只承接 W1 同域主用＋scoped construction；不宣七冊／全系統採納；`WM__W0M_W1M_ADMISSION.md` 的 `WORKSPACE_REVISION_PENDING_ADOPTION` 原樣記錄；其他 scope 需新裁決。 | 00 §0；附件 E6/E9 | `ADOPTED_SCOPED_THIS_ROUND`（限 W1） |
| `W1-D09` | 歷史 667/694／絕對路徑／CH-07 identity-only／CRLF 混帳 | 採當期 C0/H0/consumer pins；來源用可攜相對 locator＋source root；fresh receive 重算 raw；CH-07 只記 identity，不冒可還原 bytes；CRLF 不 normalize 後 hash。 | 00 §9；05 sources；03 N11 | `IMPLEMENTED_IN_PACK` |

---

## 12｜15→6 遷移（單一主包）

| 舊檔 | 新落點 | 必須保留的實質 |
|---|---|---|
| `00_WAVE_RUN_MANIFEST.md/.json` | 00＋05 | 六身份、Goal/FUO/Done、effect、claim、holds、host ledger；不把 author Done 複製成產品 Done |
| `01_SOURCE_SCOPE_AND_CONSTRUCTION.md` | 00/01/02 | source/scope、P01–06、四 API、BodyResolver、七 Seam、W0 D01–08 |
| `02_ORIGINAL_CONTRACT_REFS.json` | 05＋00 | 原 PI/PD/ECP/TQAEP refs；缺 ref null＋reason，不發假 ACK |
| `03_DEV_ECP.md` | 01 | 38 ID、pre/post、WriteSet、readback、restore、admission；不繼承 universal registry |
| `04_OPS_ECP.md` | 02 | 29 ID、Host/ACL/receiver、activation/invoke/serve/consume、recovery |
| `05_PLANNED_TQAEP.md/.json` | 03 | 13 ID、原分母、fixture/oracle、ExpectedRaw、observation 層 |
| `06_PERMISSION_STOP_RESUME.md` | 00/01/02/04 | 單人 issuer、scoped grant、stop/resume、UNKNOWN reconcile |
| `07_EVIDENCE_AND_CHECKER.md` | 03＋證據附件 | 五 pin、NotCovered、Checker/Consumer 分立、未跑 actual=null |
| `08_AS_BUILT_AND_HANDOFF.md` | 00 expected＋真 W1 CLOSEOUT | LastGood/ChangeCone/接收；作者 AsBuilt 不冒產品 |
| `09_README_RUN_ORDER.md` | 00 DAG＋04 | 真下一合法動作、依賴方向、有限修補 |
| `W1_START_THIN_PROMPT.md` | 04 | GOAL/SOURCE/SPEC/EXECUTE/HARNESS LOOP/DONE；不再定義新權限 |
| `SOURCE_MANIFEST.json` | 05 | 來源 bytes/SHA/span/rights/selection；歷史 16/17 分帳 |
| `PACKAGE_FILE_MANIFEST.json` | 05＋外置 seal | SHA/self exclude/path/duplicate/bytes；舊投影需才生成 |

舊十五檔只在真舊 consumer 需要時生成 projection，不作第二 canonical。

---

## 13｜W2–W4 欄級交接

| 下游 | W1 交出 | 不作為 W1 前件 |
|---|---|---|
| W2 | 六檔/ABI/effect schema/scope/entry/consumer pins、DEV/OPS candidate、`W1_UPSTREAM_CHANGESET.md` | W2 protected effect／全 recovery／多效果矩陣 |
| W3 | frozen candidate／oracle／fixture、ExpectedRaw、作者 raw、`W1_ABI_BOUND` 等 HOLD、compare/九鍵接口 | W3 全 FAR／Challenge／Publisher |
| W4 | Host 21 格＋U-017/U-028、profile/fit/NotCovered、claim ceiling | W4 Independent／Release／public push |

W1 產品 scope 預定：`FHS-5_PLP/W1/CONTROL_PACK` 之六檔直讀、四 API、Guide/TPM、CODEX 主 Host 與第二不同小包；實作 root 由 04 依真 repo/ACL late-bind，不在本檔預先寫死。
