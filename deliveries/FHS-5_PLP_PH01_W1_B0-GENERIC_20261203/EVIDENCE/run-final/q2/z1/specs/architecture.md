# Architecture SPEC

- subject_id: `FHS-5_PLP/W1`
- scope: `W1-NF-01`
- profile: `GENERIC_CODEX_NATIVE_FIRST`
- manifest_sha256: `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc`
- source_set_sha256: `a176836bf54cd5ebcbed02d96fabd25d7e310f858db1fa5c221c36463e832428`
- manifest_identity_sha256: `976615d84cdb1da4ece22f9c8141493852dd9c8124b2f55fbf876e1d4481a6e2`

<!-- source: 00_W1_PI_PD.md:272-288 sha256=5126eeb057fb2d80bae9cb869473f4e4fadf01c8a7f54f928473a90e011b9689 -->
## 5｜Program SPEC：六 WP、typed DAG 與每 WP 契約

| WP | Input → Operation → Output | Consumer | ACC／NEG | 本輪 |
|---|---|---|---|---|
| `WM1-P01` Identity/Reuse | H0/六檔/六冊/W1M/舊 15/impl/plugins → pins、alias、entry、rights、14 HOLD → `CapabilityLedger` | P02/P04 | A01/A05；錯 pin/alias 拒；不要求三 Host installed | DOC_CHECK_ACTUAL（H0/六檔 bootstrap） |
| `WM1-P02` ABI Crosswalk | 舊 15/6、Guide/Bridge/TPM → 逐欄 source/target/type/required/transform/loss/readback；兩個包 | P03/P05 | A04/A06；缺 B／effect／resume、同尾碼冒兼容拒 | DESIGN_WALKTHROUGH |
| `WM1-P03` Reader/四 API | 真六檔/root/span → inspect/explain/render/compare、Guide 四函式、TPM 四契約 | Native/P04/W2 | A02/A04；path/UTF8/duplicate/hash/span 拒 | PLANNED（entry 未建） |
| `WM1-P04` Host Actual Read | P03 entry → CODEX loader/invoke/served/consumed；不同包 | P06/W4 | A03；skill bytes≠Loaded；其他 Host 分帳 | PLANNED（CLI 存在，W1 entry 未建） |
| `WM1-P05` Adversarial ABI | 凍結 case → source drift/scope/unknown/clause/path/secret/legacy/OFF/假 ACK/多鍵 | P02/P03 | 每負例 fail-closed；未跑 NOT_RUN | DESIGN_WALKTHROUGH＋13 case planned |
| `WM1-P06` AsBuilt/Next | P04/P05/pins/delta → actual/NotCovered/checker/consumer/handoff | W2/W3/W4 | 未驗 Host 不升格；partial 誠實 | PLANNED |

**DAG**：`P01→P02→P03→P04`；`P02→P05`；`P03→P05`；`P04→P05`；`P04→P06`；`P05→P06`。P05 的 FAIL 回 P02/P03 新 revision，不是同輪 cycle。

**Edge 類型**：`HARD_PRE`（同 op 真必要）、`OPTIONAL_INFO`（可用則用）、`POST_EVIDENCE`（後驗，不倒卡）、`DEFERRED`（後波）、`UNVERIFIED`（證據不足）。`P04` 最終 `Consumed` 是 `POST_EVIDENCE`，不是 P03 前件；W1 `bootstrap receive` 才是准入前件。

---

<!-- source: 00_W1_PI_PD.md:289-290 sha256=dc23de8db0fe0e2eeacb80664a91a2a67483992bf85684e390873c03a7a9821d -->
## 6｜TPM/Reviewer、Guide、Bridge 契約

<!-- source: 00_W1_PI_PD.md:321-335 sha256=d84fe3b76b740c7a78e6c34b43cd3473cff5286e25bf0d64917294fe6a1483a4 -->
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

<!-- source: 00_W1_PI_PD.md:336-350 sha256=51e67d93a15d5f8fdeb487b0c73f45d389927e55f1fcff311585fb3bdd73fe73 -->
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

<!-- source: 00_W1_PI_PD.md:351-369 sha256=b862e5479b2eae0275bc43e011178e41e859ed49543c51c561745a404b035f94 -->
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

<!-- source: 00_W1_PI_PD.md:370-406 sha256=71edc50f7b0c2dcade49ff7bfcc2f44909909d2d99b0f1c19bf8fd9b178f11f0 -->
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
