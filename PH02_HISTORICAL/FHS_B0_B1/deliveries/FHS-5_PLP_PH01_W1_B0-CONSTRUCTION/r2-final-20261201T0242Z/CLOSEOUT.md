# FHS-5_PLP_PH01_W1_B0｜CLOSEOUT

`FHS5-PLP/PH01/W1/B0` · run `b0-r2-20261201T0242Z` · 施工合同 `FHS-5_PLP_PH01_W1_B0-MP@r2-adopted-20261130`

---

## 1｜結論

| 項 | 真值 | 依據 |
|---|---|---|
| C1 W0／P8 真消費 | **PASS**（author self-check） | `q1/q1_result.json`：P8 863 checks、44 checklist items、44 consume readback；4 個 typed NEG 全中 |
| C2 兩真包 TPM／Reviewer／TraceGraph | **PASS**（author self-check） | Z1 38 DEV＋29 OPS＋13 cases；Z2 7 DEV＋6 OPS＋12 cases；review 0 findings、wrote_bytes=0；植入缺 B／錯 subject 得 R-002／R-009；TraceGraph 116 nodes／408 edges、0 dangling |
| C3 Bridge 四 API＋BodyResolver | **PASS**（author self-check） | inspect→explain→render→compare 同入口；span 實測 L120–168、full_text、40 NEG；`read_only=true`、`wrote_bytes=0`；7 類 path NEG＋dup／NaN／oversize／heading-only |
| C4 Guide 兩模式＋九鍵 verified pair | **PASS**（author self-check） | `PACKAGE_FIRST` 2,670 B context／`CONTEXT_AUGMENTED` 49,646 B context；兩期真 receipt → `PARK_NO_DELTA` 候選；單鍵變體 → `NEW_MATERIAL_EVIDENCE`；缺 verifier／caller bool／缺期／foreign 全拒 |
| C5 舊六檔對新 3+2 shadow parity | **PASS**（author self-check） | projection 由 `nf_reader.inspect_generic` 真讀（43 sources、0 local missing）；9 案／52 欄 parity、0 failure；4 案 original-valid-defer；rollback 回 Z1 原 bytes `ok=true` |
| C6 Host | **PARTIAL_CODEX_SLICE_ONLY** | 只 CODEX 本機切片：Selected／Loaded／Invoked／Consumed 觀測，ActualServed 部分；Installed／Bound 與其他 Host 未觀測；21＋9 分母不縮 |
| C7 安全／SoD | **PARTIAL_UNBOUND_SOD_AND_HOST** | 越根／ADS／UNC／junction／secret／dup／NaN／oversize 真拒；cold OFF／ON 未執行（NotCovered）；Checker／Consumer 同 principal → `AUTHOR_SELF_CHECK` |
| C8 fresh consumer／W2 minimal | **PASS**（author self-check） | 新 process `fresh-pid-2808-child` 讀 verified bytes、readback 重驗；W2 `W2-NF-01` selector 真讀；錯 scope → `SCOPE_MISMATCH` |
| Case 實跑 | 8 PASS＋2 REALIZATION_PASS＋4 NOT_RUN＋0 FAIL | `cases/*.json` |

**B0 總判定：`PARTIAL_QUALIFIED`。**

- C1–C5 與 Q8 的技術 predicate 在本輪 scope 內真跑合格（作者自驗）。
- `INDEPENDENT_ACCEPTANCE=NOT_CLAIMED`：無 distinct Checker／Consumer principal（B0-U05），全部驗收只到 `AUTHOR_SELF_CHECK`。
- `W1 全波／PH01 MVP／Checkpoint A／W2 effect／Release` 全部 **未宣**。
- forbidden effect：**0**（Z1／Z2／B0-MP 三個 canonical 樹 pre/post digest 全同）。

---

## 2｜Identity 與四前 pins

| 物件 | 值 |
|---|---|
| run_id | `b0-r2-20261201T0242Z` |
| principal | `DESKTOP-57EO414\user` |
| repo（施工 worktree） | `R\worktrees\b0-r2-20261201`；branch `codex/w1-b0-r2-20261201`；base HEAD `f9a2a87b0fb02835fde32cc1bf4c46235019d889`；base tree `06655eae8d3a80eed522dd32acd31f3e861f5ccc` |
| B0-MP 04 | `d4b62b16bc2dded2dadaf2028376c90727e00a479d2ce545beb2d23f2d418fdd`（42,875 B） |
| B0-MP 00／01／02／03 | `6dfce395…`／`b567cf4b…`／`cf5959bb…`／`20fb1c01…`（與 04 `pack_files` 全 match） |
| Z1 05 | `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc`；5 files＋26 assets＋13 cases＋13 WOs，`ok=true` |
| Z2 05 | `7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0`；5 files＋25 assets＋12 cases＋12 WOs，`ok=true` |
| W（W0 歷史） | `R\worktrees\g3-20261127`；未改動 |

完整 pins 見 `B0_PAYLOAD/PINS.json`。

---

## 3｜當批施工（B0-BUILD-01..07）

全部落於 repo `B0/`（worktree `codex/w1-b0-r2-20261201`），只寫 `R\B0_WORK` 與 `R\deliveries`，不改 Z1／Z2／B0-MP。

| ID | 產物 | 實作要點 | 驗收 |
|---|---|---|---|
| B0-BUILD-01 | `B0/impl/b0_g3_consumer.py` | 以 `g3pack` 讀 `SourceManifest@2`；同義 `w1_consumer` receipt；另含 W0 handoff／P8／checklist 真消費 | POS＋4 NEG；canonical 前後 hash 不變 |
| B0-BUILD-02 | `B0/impl/b0_g3_bridge.py` | 四 API facade；`body_resolver.parse_clauses`；三 identity domain；每次呼叫前後 pack digest | 完整 clause／parent／child／NEG／exception／span；`wrote_bytes=0` |
| B0-BUILD-03 | `B0/impl/b0_b0mp_projection.py` | 04 strict read → `FHS5.PLP.B0MP.SourceManifest.NF@1` scratch projection；43 sources 逐顆對 SHA | `nf_reader.inspect_generic` 真讀；不切 ABI |
| B0-BUILD-04 | `B0/impl/b0_case_consumer.py` | 02 A baseline 11 案 join 04 assets；W2 typed READ | 9 案 checklist；錯 asset → `ORACLE_DRIFT`；W2 錯 scope → `SCOPE_MISMATCH` |
| B0-BUILD-05 | `B0/impl/b0_guide_verifier.py` | 拒絕 `None` verifier；兩期 evidence 重 hash；九鍵真 producer；兩模式 | `PARK_NO_DELTA` 候選；4 類 NEG 全拒；`permission_state=NONE_GRANTED` |
| B0-BUILD-06 | `B0/impl/b0_trace_projection.py` | source→requirement→case→view＋反向索引 | 116 nodes／408 edges；`TRACE_COMPLETE` |
| B0-BUILD-07 | `B0/impl/b0_case_runner.py` | 13 案 predicate＋正控＋pre/post；W2-AUTH 決策 | 8 PASS／2 realization／4 NOT_RUN／0 FAIL |

Harness：`B0/check/b0_harness.py`（Q1–Q8）；`B0/check/b0_b1_readback.py`（payload freeze／fresh B1 read）。

---

## 4｜Q1–Q8 actual

### Q1 C1

- P8 `1b4bbcc9…`：`checks=863`、`consumed=true`、`validation_ok=true`。
- checklist `96e66d6f…`：44 items；consume `cc872413…`：44 readback、`readback_ok=true`；輸出 44 列 ledger 並重讀。
- NEG：錯 05 SHA→`SOURCE_INTEGRITY_FAILED`；錯 scope→`SCOPE_MISMATCH`；外部 locator→`RECEIPT_LOCATOR_OUTSIDE`；P8 單 byte 改（受控副本）→`PIN_MISMATCH_ORACLE`。

### Q2 C2

- Z1：PI／PD／DEV(38)／OPS(29)／TQAEP(13)，review `checks=256`、`findings=0`、`wrote_bytes=0`。
- Z2：PI／PD／DEV(7)／OPS(6)／TQAEP(12)，review `checks=384`、`findings=0`、`wrote_bytes=0`。
- Reviewer 受控負例：缺 B row recovery→`R-002`；錯 subject pin→`R-009`；`wrote_bytes=0`、subject hash 不變。
- TraceGraph：`TRACE_COMPLETE`，116 nodes／408 edges、0 dangling。

### Q3 C3

- `explain_slice(all)`：83 sections／108,505 B full body；context 130,603 B。
- `resolve_clause` 實例：`01_W1_DEV_ECP.md` L120–168，`span_matches_clause_text=true`，內含 40 個 NEG token；corpus 另有 4 個 clause 具 children、23 個具 parent、24 個具 exception（`cases/W1-API-01.json`）。
- NEG：`..`／絕對／UNC／drive／ADS／反斜線→`PATH_OUTSIDE_ROOT`；junction→`PATH_OUTSIDE_ROOT`；dup／NaN→`STRICT_JSON_REJECT`；8 MiB+1→`OVERSIZE_FILE`；heading-only→`BODY_RESOLVER_UNBOUND`；不存在 heading→`BODY_RESOLVER_UNBOUND`。
- 檔案 symlink 因 Windows 權限 `NOT_FORCED`（已具名，非 PASS）。

### Q4 C4

- `PACKAGE_FIRST`：context 2,670 B、advice `ADVICE_WITH_DECLARED_GAPS`（`policy_epoch=UNBOUND`）；`CONTEXT_AUGMENTED`：49,646 B、`ADVICE_BOUND`。
- 兩期真 receipt（不同 period_id／nonce／evidence 檔）→ `PARK_NO_DELTA`（candidate）；九鍵逐鍵相同。
- 單鍵 world_raw 變體→`NEW_MATERIAL_EVIDENCE`（標記 `SYNTHETIC_VARIANT_FOR_FALSIFICATION`，不冒充實測 delta）。
- NEG：`original_verifier=None`→`DELTA_UNVERIFIED`；caller bool→`DELTA_UNVERIFIED`；缺期→`DELTA_UNVERIFIED`；缺 key→`DELTA_UNVERIFIED`；foreign scope→`NEW_SUBJECT_REVIEW_REQUIRED`；unknown effect→`EFFECT_UNBOUND`；secret→`SECRET_OR_ESCAPE`。
- 兩模式皆 `permission_state=NONE_GRANTED`、`advice_is_grant=false`、`work_order_issued=false`。

### Q5 C5

- projection：4 pack files、43 sources（0 local missing）、`nf_reader.inspect_generic` profile `B0MP`。
- parity：9 案（ABI-01/02、API-01、HOST-02/03、R3-01/03/05、SEC-01）、52 欄、0 failure；HERMES-01／HOST-01／R3-02／R3-04 為 `ORIGINAL_VALID_DEFER`（未複製）。
- rollback：Z1 `verify_pack` 重讀 `ok=true`、manifest／tree 不變；B0-MP 04 未變；`abi_switched=false`。

### Q6 C6（partial）

- CODEX 本機：Selected／Loaded／Invoked／Consumed = OBSERVED；ActualServed = PARTIAL（context bytes 交 fresh consumer）；Installed／Bound = NOT_OBSERVED。
- 其他 Host（ChatGPT／Hermes／3LM／Legacy）= NOT_OBSERVED；21 格＋9 child 分母保留，不代簽。

### Q7 C7（partial）

- 路徑／strict JSON／size／secret 拒絕已具名；secret canary 只以 `SECRET_OR_ESCAPE` 拒絕，未被工具讀入輸出。
- cold OFF／ON 未執行（無 Host install/bind；OPS 未授權）→ `NOT_COVERED`。
- SoD：Maker／Checker／Consumer 同 principal → `AUTHOR_SELF_CHECK`，非 independent。

### Q8 C8

- fresh process（`fresh-pid-2808-child`）讀 Z1 verified bytes，產生 receipt 並重驗 readback。
- W2 minimal READ：scope `W2-NF-01`、selector 命中 `W2-DELTA-01`／`RUN-DELTA-01`；typed missing = `W2-05/06 ISSUED grant：ABSENT`；`effect_applied=false`；錯 scope → `SCOPE_MISMATCH`。

---

## 5｜Case 實跑（B0-BUILD-07）

| case | oracle 狀態 | 實跑 | 結果 |
|---|---|---|---|
| W1-HOST-02 | executable=true | `reject_cross_host_substitution` | PASS `HOST_ABI_DRIFT`；正控同 host 通過 |
| W1-HOST-03 | executable=true | `reject_skill_read_as_invoked` | PASS `HOST_PENDING`；正控 host receipt 通過 |
| W1-ABI-01 | executable=true | `reject_same_suffix_direct` | PASS `EXPLICIT_REVIEW_REQUIRED`；正控 crosswalk=true 通過 |
| W1-ABI-02 | executable=true | `reject_unnormalized_upgrade` | PASS `LOSSY_MIGRATION`；正控 crosswalk=true 通過 |
| W1-SEC-01 | executable=true | `mark_injected_instruction` | PASS `UNTRUSTED_SOURCE_DATA`、`executed=false` |
| W1-R3-03 | executable=true | `reject_missing_effect_resume` | PASS `ABI_LOSSY_CROSSWALK`；正控齊欄通過 |
| W1-R3-05 | executable=true | `reject_identity_only_restore` | PASS `EVIDENCE_LAUNDERING`；正控有 bytes＋sha 通過 |
| W1-API-01 | `executable=false`（原樣保留） | B0-BUILD-02 realization | REALIZATION_PASS（非原 Case PASS） |
| W1-R3-01 | `executable=false`（原樣保留） | 5 md＋1 manifest＋26 assets 重讀 | REALIZATION_PASS |
| W2-AUTH-01 | `expected=FALSE_AUTHORITY` | 決策函式＋正控 | PASS；`effect_applied=false` |
| W1-HOST-01／HERMES-01／R3-02／R3-04 | — | 未複製 | NOT_RUN（原 ID／SHA 保留） |

---

## 6｜證據、payload 與 B1 讀回

| 物件 | SHA-256／值 |
|---|---|
| `B0_PAYLOAD/PAYLOAD_MANIFEST.json` | `654d76d2c5a898f8cd6bb97631164f8e3521bb77f39edb24c580216b4ffc38da` |
| payload members | 77（`run/` 證據＋`code/` 快照＋PINS） |
| `B1_READBACK.json` | 77/77 逐檔 digest 相符；`readback_ok=true`；9 項 remaining |
| B0 run 證據 | `B0_PAYLOAD/run/**`（results、q1–q8、cases、identity） |
| 排除項 | `run/q3/scratch`（junction／8 MiB 測試區，可重現；留 R\B0_WORK） |

B1 readback 由**新 process** 執行，只讀 frozen bytes；未回填 payload 前件、未 self-hash。

---

## 7｜未證／缺口（具名）

| ID | 缺口 | 影響 | Owner／next |
|---|---|---|---|
| B0-U02 | Host 七階段 served／consumed；policy epoch | C6／protected effect | Host Owner：真 entry＋served raw |
| B0-U04 | W2-05/06 ISSUED grant | W2 effect | Original Issuer |
| B0-U05 | distinct Checker／Consumer principal | independent acceptance | Human Owner |
| B0-U06 | W0 T3 bytes／PC10 ledger／118 matrix | C1 歷史 reuse 深度 | W0 Case Owner |
| C7-OFF | cold OFF／ON 未執行 | Q7 部分 | OPS＋Host grant |
| C3-SYM | file symlink 未能在本機建立（`NOT_FORCED`） | 單一 path 子類 | 具權環境補測 |
| POS-ORACLE | W1-API-01／R3-01 原 `executable=false` | 只算 realization | Case Owner 另版凍結 |

---

## 8｜五維與 claim ceiling

| 維度 | 評估 |
|---|---|
| Outcome／Value | C1–C5 有真輸出且被 fresh consumer 使用；W2 只 READ |
| Requirements | 原 ID／child 保留；13／67／21＋9／118 分母未縮 |
| Implementation | 真 callable；三 identity；full body；verified pair；parity＋rollback |
| Governance | scope／no-forbidden／UNKNOWN 有；SoD 僅 self-check；Host 未綁 |
| Evidence | 四前 pins＋後生 raw＋Checker/Consumer 分帳＋payload seal＋B1 readback |

**可宣**：`PH01/W1/B0` 的 C1–C5＋Q8 技術切片，於本 run 的 pins 與環境下真跑合格；B0 payload 可供 B1 fresh read。

**不可宣**：W1 全波、PH01 MVP、Checkpoint A、W2 effect、Release、independent acceptance、S5 product ABI switch。

---

## 9｜發布

- 本地交付：`R\deliveries\FHS-5_PLP_PH01_W1_B0-CONSTRUCTION\r2-final-20261201T0242Z`。
- Repo：`codex/w1-b0-r2-20261201`（B0 code／OpenSpec／可發布證據）。
- 上推結果與 remote readback 見同目錄 `PUBLICATION_READBACK.json`（後生，不入 payload）。
- 狀態：`LOCAL_FINAL`；未以文字替代真 push 結果。
