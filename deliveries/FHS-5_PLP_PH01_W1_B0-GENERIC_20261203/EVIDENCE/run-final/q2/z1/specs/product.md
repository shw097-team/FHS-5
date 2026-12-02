# Product SPEC

- subject_id: `FHS-5_PLP/W1`
- scope: `W1-NF-01`
- profile: `GENERIC_CODEX_NATIVE_FIRST`
- manifest_sha256: `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc`
- source_set_sha256: `a176836bf54cd5ebcbed02d96fabd25d7e310f858db1fa5c221c36463e832428`
- manifest_identity_sha256: `976615d84cdb1da4ece22f9c8141493852dd9c8124b2f55fbf876e1d4481a6e2`

<!-- source: 00_W1_PI_PD.md:20-40 sha256=e53f5a7ac6a2e983bb96b72c6d50a2d09777b9a0e9b609efe32e308fcd392d41 -->
## G3-2 原義與原 ACC

原 12 ACC 保原名，不由 M1 新名取代：

| 原 ACC | 原義務 |
|---|---|
| `W1-A01` Source | 17 源／5+1 raw／identity／rights；W0 PRIMARY stale 具名 |
| `W1-A02` Body | 四 API full Clause／Parent／Child／NEG／Exception／span；strict BodyResolver |
| `W1-A03` Host | U-017 九 child＋3×7 stage 分證；各 owner |
| `W1-A04` ABI | source→target→transform→loss→readback；unknown 不丟 |
| `W1-A05` Split | 15→6；原 67／13／6／14 與六 WP dry-consume |
| `W1-A06` Claim | 作者／技術／產品／independent／release 分帳 |
| `W1-CODEX-01` | 正式 pack 被 TPM／Reviewer／Guide／Bridge 真消費 |
| `W1-CODEX-02` | Guide 兩模式／四函式／九鍵真雙期 |
| `W1-CODEX-03` | Bridge 四 API full body／strict UTF8／path |
| `W1-CODEX-04` | 四契約同身份、Reviewer 真 FirstFail |
| `W1-CODEX-05` | 至少第二個非 briefcheck 工作包 |
| `W1-CODEX-06` | CODEX actual consumed；Chat／Work／Hermes 分帳 |

`W1-ACC-01..12` 只作 local checklist alias，不假逐一等值；原 `A05 Split` 不被 Guide／Recovery 吞掉。

<!-- source: 00_W1_PI_PD.md:176-197 sha256=d47ece44c57d04434262101b17a8054ad5e73284d10084927f5ac2e439f26c82 -->
## 2｜Goal／FUO／Done／Non-goals

**Job to be done**：Human Owner 要一份可被 TPM/Reviewer、Guide、Bridge 與 CODEX Native 直接讀取的 W1 控制包，使下一位 Executor 不必猜上游要求、不必重造平台，可在實際授權與 ACL 內把 W1 產品入口建好、跑完 13 原案與必要子例，交出真 W1 CLOSEOUT/HANDOFF。

**本輪（文件）FUO**：五份 MD＋一份 strict JSON 主包，具備完整三 SPEC、六 WP、38 DEV＋29 OPS per-ID 可執行映射、13 原案與 N01–04/N10/N11 子例、四 API／Guide 四函式真九鍵／TPM 四契約、真 host 分帳、D01–09 實質落地、可重算 digest 與外置 seal；文件義務以真檢查證明。

**W1 產品 FUO（後續 04 執行）**：同一 scope 的六檔主包被 TPM/Reviewer、Guide、Bridge 真讀取；CODEX Native 真 parse/use 契約與 Context，完成至少一個可觀測受界任務並由獨立 consumer 讀回；至少另一個非 briefcheck 的不同工作小包可重用同一 ABI；13 原案與適用子例有真 POS/NEG raw；其他 Host 各自分帳。

**Done 分層**：

| 層 | Done 條件 | 本輪狀態 |
|---|---|---|
| 文件主用 | PKG-01～05 必要義務通過、六檔完整可讀、D01–09 實質落地、主用與施工授權已記錄、外置 seal 可重算 | 本輪完成（見證據附件 E7–E9） |
| Bootstrap 接收 | H0/六檔可被 native 讀取並回報 next/op/inputs/expected/stop | 本輪真執行（DOC_CHECK_ACTUAL／BOOTSTRAP_CONSUME_ACTUAL） |
| W1 產品 | P01–P06、D1–D7、O1–O6、13 案真跑、獨立 Checker/Consumer | `NOT_RUN`（本輪不做） |
| 正式准入 | `W1_NF_VALIDATED`／Independent／Release | `NOT_CLAIMED` |
| `W1_EXECUTION_READY` | 主用／同域授權＋bootstrap＋實際入口／root／ACL／inputs＋首個合法操作 | **READY（2026-11-25）**：worktree `codex/w1-nf-r2-20261125`、`W1/impl/w1_nf_reader.py`、16/16 tests、`inspect` raw；最終產品 consumed 仍 `NOT_RUN` |

**Non-goals**：不建第二 Runtime／Queue／Dispatcher／Issuer／Reader／Registry；不把 W0 briefcheck 或 44 receipts 當 W1；不把 13 案 PASS 當全產品；不提前做 W2–W4；不修改 W0/M/B/WM/W1M/舊 primary/oracle；不讀密鑰；不發布 GitHub；不以文件主用冒充產品驗收。

---

<!-- source: 00_W1_PI_PD.md:198-229 sha256=24c320025f4bcb8187494ff283aa3445a2eb44f5796cf5d935fdc14106e66fc6 -->
## 3｜Product SPEC：P01–P06 與 12 ACC

| ID | 產品要求（可觀測） | IO | ACC／NEG | Consumer |
|---|---|---|---|---|
| `P01` | 真 H0、六檔、六冊、W1M、舊 W1 code/manifest、plugin alias、version、rights 與 14 HOLD 完成一次 freeze；選兩個不同真工作小包 | manifest/root/plugin → SourceIndex／CapabilityLedger | A01/A05；錯 pin、同名異 SHA、alias 推定拒 | P02/P04 |
| `P02` | 15→6 與 ABI 逐欄 crosswalk：source→target→type→required→transform→loss→readback；unknown 保留或拒 | 舊 15/6、Guide/Bridge/TPM → ABICrosswalk／LossLedger | A04/A06；同尾碼、drop unknown、缺 B／effect／resume 拒 | P03/P05 |
| `P03` | 建／修六檔 reader、四 API＋BodyResolver、TPM 四契約/Reviewer、Guide 四函式/兩模式/九鍵；真 entry/version | 真六檔/root/span → ContextBundle／ContractBundle／ThinPrompt | A02/A04；path/UTF8/duplicate/hash/span 不符拒 | P04/P05/W2 |
| `P04` | CODEX 正式入口真載入/調用；Native 真 parse/use Context 完成受界任務；獨立 consumer readback；不同小包再用 | P03 entry/context → Invocation／Served／Consumed raw | A03/A05；skill bytes≠Loaded、exit0≠served、只 hash 不算 consumed | P06/W4 |
| `P05` | 13 原案＋N01–04/N10/N11 子例；真 fixture/oracle/runner；獨立反證與 OFF／安全／雙期／假 receipt | frozen case → AdversarialABIReport／NotCovered | A02/A03/A04；每負例 fail-closed，未跑 NOT_RUN | P03/P06 |
| `P06` | P04/P05 raw、獨立 Checker/Consumer 分開、actual/expected/NotCovered、manifest/fresh receive、受影 upstream changeset | all actual raw → W1 CLOSEOUT／HANDOFF | A06/claim；未驗不升格、合法 partial 可交 | W2/W3/W4 |

**12 ACC**（6 原＋6 CODEX）：

| ACC | 可觀測 | NEG／FirstFail | 本輪 |
|---|---|---|---|
| `W1-A01` Source | 5+1 檔與來源真 SHA／bytes／identity／rights | 同名異 SHA、假 digest、錯 root | DOC_CHECK_ACTUAL |
| `W1-A02` Body | 四 API 回完整 Clause/Parent/Child/NEG/Exception/span | heading/excerpt、錯 span、path escape | DESIGN_WALKTHROUGH（產品 NOT_RUN） |
| `W1-A03` Host | 每 Host 七階段與 21 格分證 | 跨 Host／跨階段互抵 | 部分 probe；產品 NOT_RUN |
| `W1-A04` ABI | 逐欄 source→target→loss→readback | 同尾碼、unknown drop | DESIGN_WALKTHROUGH |
| `W1-A05` Split | 15→6、67/13/6/14、六 WP dry-consume | 只列檔名、漏 ID | DOC_CHECK_ACTUAL（附件 E2/E3） |
| `W1-A06` Claim | 六維 claim 分帳 | 作者自簽 Independent／Release | DOC_CHECK_ACTUAL |
| `W1-CODEX-01` | 主包被 TPM/Reviewer/Guide/Bridge/consumer 真讀 | 只跑 W0 sample | PLANNED |
| `W1-CODEX-02` | Guide 兩模式、四函式、九鍵真雙期 | 單 evidence_sha、caller bool、假 PARK | PLANNED |
| `W1-CODEX-03` | Bridge 四 API、完整 body、六檔直讀 | 越界、注入、heading-only | PLANNED |
| `W1-CODEX-04` | TPM 四契約同工作身份、Reviewer 真 Finding | 0 defects 冒全產品、Reviewer 改 subject | PLANNED |
| `W1-CODEX-05` | 第二個非 briefcheck 小包重用 ABI | 固定 sample 硬碼 | PLANNED |
| `W1-CODEX-06` | 多 Host 分帳 | 一 Host 抵另一 | PLANNED |

**五方與 bypass**：TPM/Reviewer、Guide、Bridge、Native、Consumer 可按需獨立；合法 direct file/Git 直讀可 bypass Guide/Bridge，但 bypass 不抵 SP 產品驗收，也不得跳過安全、scope 或 identity。

---

<!-- source: 00_W1_PI_PD.md:230-271 sha256=7d453855cf2f7a6b4cb96822e766aa4d7fd91f907d86af781485e1b64c1eb22b -->
## 4｜Architecture SPEC：NF01–10、single truth、七 Seam

| ADR | 規則 | 反證 |
|---|---|---|
| `NF01` | CODEX Native 是唯一主工程調度／恢復；五方 SP 按需組合；不建第二 Runtime/Queue/Dispatcher/Issuer | 另建調度器、裸 executor 冒充五方 PASS |
| `NF02` | Generic 不預設 HGK/FABRIC/SBL/FHS/PIPD/HERMES 運行契約；Legacy 明示 Profile | 以舊 provider 缺失阻 Generic；env flag 當 OFF |
| `NF03` | 真 file/Git/process/tester/oracle/consumer 承接原 Reader/Registry/Runner/ACK | 無 OriginalReader 即停讀；假 ACK |
| `NF04` | HardEdge 需當期原義／安全／具名 producer／取得或建造路徑；post 不反卡同 op | W4/publisher 倒卡 W1；cycle |
| `NF05` | 設計≠授權；READ/DRAFT/DEV/OPS/USER/RELEASE 分帳；未知 effect fail closed | permit=true 或路徑推定發權 |
| `NF06` | 七 Seam 是資料交換，不是七 Gate；direct 合法，但不抵 SP 驗收 | 以 bypass 冒產品 PASS |
| `NF07` | W0 先證；W2–W4 不倒卡 W1；後波 planned 不冒 actual | 以 W2 READY／W4 Release 作 W1 前件 |
| `NF08` | 六檔 single truth；舊十五檔只作版本隔離 projection | 雙 canonical、自循環 digest |
| `NF09` | 原 ID／Case／Receipt／分母／observation 分帳 | 44 receipts 抵 QA26/485；policy unit 冒 E2E |
| `NF10` | FirstFail→ChangeCone→最小修補→受影重驗；保 LastGood；無 delta 不重派 | 無限 loop、假 PARK、全域 HOLD |

**單人 Owner/issuer**：同一自然人可持多個技術角色，但不因此成為第二 issuer，也不免除 Maker／Checker／Consumer 證據分立；真要求不同 principal 時必須真不同，缺則 NotCovered。

**七 Seam**（資料邊，不是 Gate）：

| Seam | Producer → Consumer | 受影資料 | 失敗 |
|---|---|---|---|
| `SM01` | Source → TPM/Reviewer | raw SHA/span/version、Req/Child/NEG/Exception | `SOURCE_IDENTITY_HOLD` |
| `SM02` | PI → PD | PI revision、ACC、constraint、capability、typed WP edge | `SPLIT_UNVERIFIED` |
| `SM03` | PD → DEV/OPS ECP／TQAEP | op、root、exact WriteSet、preimage、expected、fixture/oracle | `ECP_NOT_GRANT` |
| `SM04` | Pack → Guide | 5+1 identity/digest、Goal/FUO/Done/Scope/Effect/next | `SOURCE_IDENTITY_HOLD` |
| `SM05` | Guide/Bridge → Native | 完整 clause、source ref、constraint、context SHA、missing | `CONTEXT_SCOPE_MISMATCH` |
| `SM06` | Native → Challenge/FAR | 五 pin、argv/exit/raw、Finding/NotCovered | `EVIDENCE_LAUNDERING` |
| `SM07` | FAR/delta → Guide/Consumer | 雙期九鍵、advice、next/stop/resume、readback | `DELTA_UNVERIFIED` |

**Digest domains（D03）**：

| 名稱 | 定義 | 不相等於 |
|---|---|---|
| `file_sha256` | 該檔原始 bytes 的 SHA-256（CRLF 不 normalize） | manifest／source-set／context |
| `pack_manifest_sha256` | `sha256(raw 05_W1_SOURCE_MANIFEST.json bytes)` | 五 MD 的 file_sha256 |
| `source_set_sha256` | 對已排序的 `id|sha256|bytes` 行以 UTF-8＋LF 串接後 SHA-256（本包 05 `digest_contract` 明定） | package tree／context |
| `context_sha256` | `sha256(context_utf8 bytes)`；context 必含 subject/scope/source refs/constraints/untrusted markers | package／manifest |
| `package_tree_sha256` | 對 `path|bytes|sha256` 排序、UTF-8＋LF 串接後 SHA-256（若需） | 單檔 SHA |
| legacy `package_sha256` | 僅在舊 consumer 明示等價時映射，否則 loss／EXPLICIT_REVIEW | 新 manifest SHA |

---

<!-- source: 00_W1_PI_PD.md:438-459 sha256=6a610cf16dd4f99705d4893982f90f6d0f773f7e2e4b8463d4a9fb1315ffec43 -->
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

<!-- source: 00_W1_PI_PD.md:460-468 sha256=ca04c7c35cee1682c06b6c13e7d04fc8c8dd7dca033835ab5c6d1c0693422167 -->
## 13｜W2–W4 欄級交接

| 下游 | W1 交出 | 不作為 W1 前件 |
|---|---|---|
| W2 | 六檔/ABI/effect schema/scope/entry/consumer pins、DEV/OPS candidate、`W1_UPSTREAM_CHANGESET.md` | W2 protected effect／全 recovery／多效果矩陣 |
| W3 | frozen candidate／oracle／fixture、ExpectedRaw、作者 raw、`W1_ABI_BOUND` 等 HOLD、compare/九鍵接口 | W3 全 FAR／Challenge／Publisher |
| W4 | Host 21 格＋U-017/U-028、profile/fit/NotCovered、claim ceiling | W4 Independent／Release／public push |

W1 產品 scope 預定：`FHS-5_PLP/W1/CONTROL_PACK` 之六檔直讀、四 API、Guide/TPM、CODEX 主 Host 與第二不同小包；實作 root 由 04 依真 repo/ACL late-bind，不在本檔預先寫死。
