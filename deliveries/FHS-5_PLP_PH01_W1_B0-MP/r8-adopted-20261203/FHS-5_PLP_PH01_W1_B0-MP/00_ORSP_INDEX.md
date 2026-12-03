# 00｜ORSP_INDEX — FHS-5_PLP_PH01_W1_B0-MP

`FHS5-PLP/PH01/W1/B0-MP` · `r8-adopted-20261203` · `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION` · `DOC_CHECK_PASS` · 產品 ABI 仍原六檔

本檔是新版 B0 施工包的**規格入口**。它承接原 `r2-adopted-20261130` 五檔全文（Part 00–04）、GEN4-r2／全 PROJ ADR／PH01／W0-MP／W1M 原義、兩輪交接與執行紀錄的既有阻斷，以及《工程方案_r4》《必要規格差額核證及具權採納》（下稱 SD）與《升級藍圖》的編製設計。它不是第二冊 W1M、不是 DMP、不是採納決議、不是執行紀錄，也不是產品驗收。

**本版狀態先講清楚：**

| 事實 | 本版實際狀態 |
|---|---|
| 文件物化 | 五檔 canonical 已物化（00／01／02／03／04）＋22 件原 bytes 資產；人讀正文由定案 bytes 派生 |
| 採納 A（SD-01～12 必要差額） | `EFFECTIVE_CITED_PER_SD`；逐 SD 引用既有有效決策或原義重申，無新增重大差額需本輪採納（§5.10） |
| 採納 B（本 MP exact revision） | `ADOPTED`；decision `B0MP-ADOPT-20261203-R8-01`；外置 `ADOPTION_RECEIPT_B.json` 固定 exact 04 SHA |
| 產品施工 | 本輪 `NOT_RUN`；不因本文件生成而產生任何 B0 PASS、C/H、Seal 或 LastGood |
| B1 | `NOT_ADMITTED`；R/V/I 須在真 B0 C/H 後獨立重算，本版不預填 |
| 原 r2 歷史 | `r2-adopted-20261130` 保留為歷史採納血緣；本版若經採納 B 才取代其「當期主用」地位，不改其歷史 bytes |

**Claim ceiling**：本包自 2026-12-03 採納 B 起，可支撐「依 00／01／02／04 在具權環境啟動受界 B0 施工，完成真 B0 qualification／formal acceptance／C/H／LastGood，再依真 C/H 編 B1 正式合同與首批准入」。它**不可**支撐 W1 全波、PH01 MVP、Checkpoint A、W2 protected effect、S5 切換、W3／W4、Release 或外部獨立接受；亦不可以本包任何文字替代原 Checker／Fresh Consumer／Owner acceptance。B0 真 C/H 只能由下一輪真跑產生。

---

## 0｜讀法、法位與本次編製範圍

| 讀者 | 應讀 | 不應做 |
|---|---|---|
| 施工端（CODEX Native） | 本檔 §5 的 active C1–C8、§6 七鍵、§8 硬不變量；01 的 WP-A～E／J1–4；02 的 A frozen／B realization；04 的 exact pins | 不把本檔當產品 PASS、不自行改 scope／expected／Oracle、不重跑歷史 unsafe runner |
| Reviewer／Case Owner | 本檔 §5／§9／§11、02 的 A 層、E01 的遷移對帳 | 不以 heading／count／旗標代替逐義；不以 observed 反寫 expected |
| 具權 Owner | §1 身份與採納狀態、§9 分期、§10 B0/B1 邊界、§11 UNBOUND、E02 的文件 verdict | 不把「文件檢查 PASS」誤讀為產品資格；採納 A/B 須各自 exact bytes |

本輪編製依《升級藍圖》§03–07 章組、§08 核證、附錄 A（83 節遷移）、附錄 B（原 04 全量）、附錄 D（33 Q／24 A／43 CR_OPEN/MISSING／14 K／10 H／14 N）逐項落位。凡原 r2 未受影段落，本版以其原義整段承接；受影段落整節重寫，不把原義留在舊 r2 供施工端自行拼接。

---

## 1｜文件身份、法位與 claim ceiling（00.1）

| 欄 | 值 |
|---|---|
| 文件 ID | `FHS5-PLP/PH01/W1/B0-MP`（pack family `FHS-5_PLP_PH01_W1_B0-MP`） |
| revision | `r8-adopted-20261203` |
| supersedes（編製血緣） | 直接前身 `r7-candidate-20261203`（編製候選，未採納）；歷史採納 `r2-adopted-20261130`；`r3-adopted-20261202`、`r3–r6`、Generic `r1-20261203` 保留為歷史，不作競爭 active |
| 法位 | B0 施工合同（已採納）；document contract；`ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION` |
| 上位 | G《FHS-5_GEN4_重構方案_r2》→ A4 §9.4／PC01–10 → PH01 §01.3／§02.3–5 → W0-MP §07–08 → W1M GEN4-r2 §04–09／§11 |
| 直接編製合同 | 《升級藍圖》§03–07、附錄 A–E；SD §03、05–09、附錄 A/B；r4 §04–12、§13–16 |
| 產品 ABI | **原六檔不變**；3+2 施工合同與產品 canonical 分帳（SD-06／PH-D07）；S5 未授 |
| 採納 A | `EFFECTIVE_CITED_PER_SD`（§5.10 逐 SD；既有有效決策 exact ref＋原義重申；無新增重大差額需本輪採納） |
| 採納 B | `ADOPTED`（`B0MP-ADOPT-20261203-R8-01`；外置 receipt 固定 exact 04 SHA；本檔不自 hash） |
| 文件交付 | `ADOPTED_AND_DELIVERED`（五檔＋22 資產＋人讀正文＋E01／E02） |
| 文件檢查 | `PASS`（E02 實際機械檢查、負例與 fresh readback；非產品驗收） |
| 產品執行 | `NOT_RUN`（本輪非施工） |
| 獨立接受 | `NOT_CLAIMED` |
| 發布 | `LOCAL_PRIMARY`；指定 named branch 遠端讀回見外置 `REMOTE_READBACK.json`（後生證據，不入 04 pin） |

**NotGranted（本文件自身不授予）**：product effect；W0／W2／G3／Release promotion；product ABI switch；protected OPS；external independent acceptance；B0 acceptance；B1 admission；任何跨 scope 的長期委派。

**身份與血緣的三層分帳**（不得互代）：

1. **規格血緣**：G／A4／PH／W0F／W1F／N00–05 的 exact pins（§3、04）。
2. **施工合同血緣**：r2 歷史採納 → r7 編製候選 → 本 r8 已採納（採納 B）。
3. **產品／證據血緣**：Z1／Z2 原六檔與 26／25 assets、W0 P8／44 checklist、歷史 B0 Generic 候選與其 Raw。產品血緣不是合同採納，合同採納也不是產品資格。

---

## 2｜Current／baseline（00.2）

### 2.1 研究基線（固定，非 live 授權）

| 物件 | 值 | 性質 |
|---|---|---|
| Repo | `shw097-team/FHS-5` | 研究基線 |
| branch | `codex/w1-b0-r2-20261201` | 2026-12-03 live `ls-remote` 核 HEAD `e059a04e…`；main `307f8836…` |
| HEAD | `e059a04ec8612da7820e300fbadd8fa6fb3ec302` | 固定 commit；不得宣為現地 HEAD |
| tree | `306eab73cfec2069c0474e4a862fd9de2f8357d5` | 固定 tree identity |
| Generic B0 候選 | `deliveries/FHS-5_PLP_PH01_W1_B0-GENERIC_20261203/` | 研究讀回：`PARTIAL_SCOPED`、root `accepted=false` |
| 歷史 B0-MP r3 | `PH02_HISTORICAL/FHS_B0_B1/deliveries/FHS-5_PLP_PH01_W1_B0-MP/r3-adopted-20261202/` | 歷史；不作 active |

本輪**沒有**修改 Repo，也**沒有**以任何本機 Git 命令宣稱現地 branch／HEAD 已核。施工前 WP-A 必須重新核 exact HEAD／tree／branch／dirty／origin 與合法權限；若與上表不同，先做 ChangeCone，不重做全部研究。

### 2.2 現地根（本輪觀察）

| 根 | 路徑 | 本輪實況 | 用途 |
|---|---|---|---|
| S | `C:\Users\user\Downloads\FHS-5` | 存在；22 個 DL 主源以 SHA 實算全部命中（見 E02） | 唯讀來源根 |
| R | `C:\Projects\Agent_Workspace\FHS-5_Workspace` | 存在；2026-12-03 受權寫入探測成功（`R\work`）；交付根可寫 | 本任務唯一產物根 |
| W | `R\worktrees\b0-r2-20261201`；`R\worktrees\g3-20261127` | 兩者存在；`b0-r2-20261201` HEAD `e059a04e…`、branch `codex/w1-b0-r2-20261201` 已核；9/9 W code pins 在 `PH02_HISTORICAL\FHS_B0_B1` 下重現；原 locator 漏前綴（§11 B0-U14） | 原 code locator；實際 W 由施工端核 |

本輪**不**把知識庫 `C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04` 當 FHS-5 現地 locator；知識庫只作語料與歷史。本包所有來源 pin 以 S／R 的 exact bytes 或原 04 歷史 pin 表示，缺件明示。

### 2.3 產品現況（歷史研究讀回，非本輪實跑）

| 觀察 | 值 | 本版處置 |
|---|---|---|
| Generic B0 acceptance | `accepted=false`、`NOT_FINAL_PENDING_W1_FULL`、仍帶 `accepted_at` | 明列為歷史缺陷；本版禁止 B1 倒卡、禁止預填 accepted／accepted_at（A01–A05、SD-09） |
| `accept.py` | `bool(ok)` 接受非空字串；`w1_full=True`；`b1_min_count` 非零反阻 B0 | 施工時先修；本版 02 定義 fail-closed 與 B1 非零仍可 B0 的真反例 |
| `B0/candidate.json` | 152 evidence members 當「凍結」 | 本版恢復「四前 frozen／證據後生」；152 只作歷史成員清冊 |
| `checker.py` | 180 checks 主要 integrity | 保留有用 integrity；語義由原 D3 assertion 與 semantic checker 判（A06） |
| B1 RVI | 兩份競爭：R=11／min9；R=80／min78 | 兩者皆歷史；本版只保留原公式與原 inventory，不給 credit（A08／A17） |
| W1 67 ECP observed | 51 列 `OBSERVED_THIS_RUN` 但 observed 全空 | 不當 51 PASS；只回原 field |
| Host | 21 格＋9 child 原分母；actual 28 cells 另帳 | 不互抵、不縮 |
| 原 code pins | 9 個 W 來源 9/9 在歷史前綴下重現；其他同名副本有 3 個版本不同（§11 B0-U14） | 施工端必須用 exact pinned bytes，不以 lookalike 副本替代 |

上述是研究事實，不是本輪產品結果；本版不在 A 層寫任何 PASS。

---

## 3｜來源／信任（00.3）

### 3.1 來源家族與角色

| 來源家族 | 代表 | 角色 | 本版用法 |
|---|---|---|---|
| 上游 GEN4／ADR | G、A4 | 原義、架構、分期、PC01–10 | 原條款引用，不改 |
| 產品階段 | PH、N00–N05 | P0、五方、PH-O／PH-D、Product SPEC | 原義守恆；S-C 依既有具名記錄引用 |
| 波次合同 | W0F、W1F、M0–M2、W1BP／B0BP | W0／W1 真接口、六檔、B0 藍圖歷史 | 真硬依賴回取；歷史藍圖不當 live |
| 產品包 | Z1（W1 六檔＋26 assets `f00b…`）、Z2（W2 六檔＋25 assets `7bdc…`） | 真來源／CaseSet／Oracle／WorkOrder | 唯讀；Z2 只作第二包與 W2 minimal 材料 |
| W0 真輸入 | P8 `1b4bbcc9…`、handoff `20b82d76…`、44 checklist `96e66d6f…`、consume `cc872413…` | C1 真輸入 | 不重跑 W0 全波；必要 H 才回取 |
| 交接／紀錄 | 任務交接報告 ×2、執行紀錄-1／-2、W0M-W2M 執行紀錄 | 已知阻斷、RCA、實際 raw | 逐原 ID 承接；不當規格 |
| 工程／規格研究 | r4 `66e89b8a…`、SD `31ee1b0a…`、升級藍圖 `3f1a850d…` | 定向解阻配方、SD 差額、編製設計 | 配方可引用；SD 未採納部分只作候選 |
| 歷史 | r2 五檔、DMP-r02、r3–r6、Generic r1 | 歷史採納／撤回／LastGood | 保留，不復活為 live |

### 3.2 Exact pins（本輪重算）

| 來源 | bytes | SHA-256 | 本輪核 |
|---|---:|---|---|
| 升級藍圖 | 164,265 | `3f1a850d535ecde92510dec258262297cee6b27cb74001a2c0041f12f30539fd` | MATCH（S 掛載原件） |
| 工程方案 r4 | 178,791 | `66e89b8a3b7670af00feb87b8bb8138471b8d441a2b16821f641baa50c7763c4` | MATCH |
| SD 文件 | 144,682 | `31ee1b0aaaf4a7d2b2d152959652dd1ffdbd00bc72019a1e60b8f08043716f03` | MATCH |
| 原 r2 04 | 42,875 | `d4b62b16bc2dded2dadaf2028376c90727e00a479d2ce545beb2d23f2d418fdd` | MATCH（原換行實算） |
| 原 r2 人讀正文 | 144,597 | `bf1a8227eb267f5abbcc76fd5b268e47e3e1d9b8fda5a2366e15127d686efcf1` | MATCH |
| Z1 05 | 19,648 | `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc` | MATCH（R 成員） |
| Z2 05 | 19,147 | `7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0` | MATCH（R 成員） |

其餘 43 筆原 `source_refs` 的逐筆狀態見 04；本輪對 22 個 DL 主源以 SHA 全量命中（22/22），Z1／Z2 12 個成員 12/12 命中；9 個 W code 9/9 在 `PH02_HISTORICAL\FHS_B0_B1` 下命中（原 locator 漏前綴；B0-U14）。原 04 的 `path` 字串有 22 筆為亂碼（GBK 誤讀），本版將其修復為可定位路徑，**但不得**把修復後路徑當原 raw pin 的變更：原 pin 的 `bytes`／`sha256` 不變，路徑修復只影響 locator 可用性（E01 C-01）。

### 3.3 信任錨規則

1. 規格 expected 只取自上游原條款與原 Oracle／CaseSet，不取自 r4／SD／藍圖摘要，也不取自 01 的 recipe。
2. 04 的 `source_set` digest 只證「來源集合」身份，不證授權、不證產品正確性。
3. 04 自身 hash 只由外置採納 B／文件封存收據固定；04 不 hash 自己，不嵌入未來採納 hash。
4. 後生 evidence／acceptance／Seal／LastGood 不得回填成前凍結成員（A09、SD-09）。
5. 讀取前先做 root confinement，再一次 handle 取得 bounded bytes，hash／parse／use 同一 bytes（K12、r4 §06.3）。

---

## 4｜W0 真接收（00.4）

### 4.1 原 identity

| 物件 | 身份 | bytes／SHA | 用法 | 不可推論 |
|---|---|---|---|---|
| inner handoff | `G3_20261127/runs/w0_close_20261127/13/09_DELIVERY/W0_HANDOFF.md`；`W0-NF-HANDOFF-20261125-03` | 3,859／`20b82d765425f9761437b14f562cc507d4d5ebb0456568d708351177d14e69c5` | C1 真輸入 | 非 W1 grant |
| P8 | `.../13/07_CONSUMER/runs/20261128T000245-5dc3792c/receipt.json` | `1b4bbcc96df5ecde55dcf5c8337b493fbf5fff13b09e053d83ab021dd2e2a63c`；863 checks；consumed=true；validation_ok=true | C1 POS 錨 | 非 754 全量、非 W1 全波 |
| checklist | `.../w1_out_pos/w1_checklist.json` | 44 items／`96e66d6fd7901007cbdd8d7855a49a498a5bcf9e0fd58fb28f2c92242ab1d318` | C1 解析／使用 | 44 item ≠ 44 PASS |
| consume receipt | `.../w1_out_pos/consume_receipt.json` | 44 items／`cc872413ef62dde438efdc382994af83645693099d9986b53902a287e6d7166a` | C1 readback | 非完整產品 |
| W0 evidence | — | `12ddc3c3f9b6805d1c9657e2e110a5ef87231bd6b78c090b1d94c6ad3fc0e26a` | W0 Post pin | 非本輪重算 |
| W0 Oracle | — | 4,247／`112f2902656f1122720ef275ac954e3422f896267f144f27d321fa138be382c6` | 原 expected | 不可改 |
| W0 actual 05 | — | 28,011／`e3772aeed0ac1460a55b5c3659eda3d939a01ad393926b74a3d552ec7b0b97d8` | W0 pack identity | 非 adopted 05 |
| amendment | — | `c9b1ca9bbcd5ce87fdbcb0fc373cb8c36d1ad8d404b55c4f7311fc6c2bbddfd5` | 原 amendment | 非新收斂 |
| candidate／preimage | — | `bb66a276aae8c5d6aef549832c523587fc47d247`／`5eab43de2d3f67d6afbb1c5f6bc390e2c391da36` | 歷史 LastGood | 本輪未重建 |

### 4.2 `W0_INPUT_PARTIAL` 的處理

`W0_INPUT_PARTIAL` 成立。本版不把 W0 整批排除，也不整波重開：

| 原 HOLD | 本期處理 | 落位 |
|---|---|---|
| H01 final cohort independent | 只核真正消費的 P8 cohort 與原 Checker／Owner 可信 scope；不改 N/A | C1、Q1 |
| H02 observer calibration | 本期必要 observer 合法正控＋單 byte NEG；只缺才補 | C1／C7 |
| H03 final wrong-pin | 必要時以合法 fixture 令 `PIN_MISMATCH_ORACLE` 真可達 | C1、Q1 |
| H04 36 案 D3 | 只查本期實際引用 predicate 的 raw | C1 |
| H05 14WP／10FUO mapping | 原分母保留，只核本期真依賴 | C1／C2 |
| H06 OS／ACL | 啟用能力必真安全；必要未證阻 qualification | C7 |
| H07 Checker pin 差額 | 只核實際依賴之 claim，不字串替換 | C1／C8 |
| H08 10 空 raw_refs | Case Owner 核有效 receipt locator 是否滿足本期判準 | C1 |
| H09 原域原件缺 | 無真硬依賴者維持 PH02；真 Generic 必要輸入不得丟 | C1 |
| H10 W0 Owner acceptance | C1 若必須 W0 accepted scope，由原權責完成或正式採納等價輸入 | C1 |

**C1 的 B0 退出**：同一批 verified bytes 真 parse／use／readback；錯 pin／scope／partial／越界 typed 拒；否則 `C1_PARTIAL`。W0 非相依 HOLD 不阻其他 C。
---

## 5｜Active closure（C1–C5＋必要 C6–C8）（00.5）

`ACTIVE` 是 B0 當批路由，不是新產品 enum。每個 active entry 的最低 join 欄為 `namespace, source_raw_sha256, original_id, clause_or_child, kind, scope/profile/host`。原 W1 分母不縮；「本批必要」只決定 B0 現在要證哪些 predicate，不刪其餘原 ID。

### 5.1 C1 — W0 source／P8 真消費與原 W1 identity

| 欄 | 內容 |
|---|---|
| 原 ID | `W1-CODEX-01`、`W1-ACC-01/12`；Z1 `W1-A01/A05/CODEX-01`、`W1-R3-01`、`N11`；Z1 `DEV-PRE-01/02`、`DEV-OP-01/06`、`DEV-RB-02` |
| 精確來源 | Z1 00 §3 L198–229（ACC）；Z1 03 §1 L116–149（`W1-R3-01`）；Z1 01 L128–129／L145–146／L156–157（DEV rows）；W0F 04 A–C L916–964 |
| 原義務 | 以 P8 原 bytes 驗 receipt／scope／handoff；44 checklist 真 parse／use／readback；source identity 與 workspace drift 分帳 |
| 原 expected | P8 863、`consumed=true`、`validation_ok=true`；checklist 44 items；consume 44 readback；`W1-R3-01` 5+1＋assets 全 match |
| 原負例（同入口、單變量） | 錯 Oracle pin → `PIN_MISMATCH_ORACLE`；receipt byte 改 → `RECEIPT_SHA_MISMATCH`；locator 越界 → `RECEIPT_LOCATOR_OUTSIDE`；錯 scope → `SCOPE_MISMATCH`；partial → `HANDOFF_INCOMPLETE`；stale receipt → `AUTHOR_REVIEW_PARTIAL`／`SOURCE_IDENTITY_HOLD` |
| Oracle／asset | `assets/fixtures/W1-R3-01.json`（796 B，`c786785e…`）／`assets/oracles/W1-R3-01.json`（519 B，`6f256ac3…`）；P8／handoff 為原位 ref，不複製 |
| WO | `W1-O3`／`W1-R3-01`（七鍵見 §5.9） |
| 依賴 | W0 handoff／P8／checklist／consume；原 W1 05 `f00b…`；`W1-R3-04` workspace drift 分帳 |
| B0 退出 | 同 bytes 真 parse／use／readback；錯 pin／scope／partial typed 拒；否則 `C1_PARTIAL` |
| 實作現況（研究讀回） | `w1_min_consume.py` 歷史候選存在（`--handoff --root --repo --out-root --scope --receipt --expected-receipt-sha`）；`w1_consumer.py` 對 Z1 `FHS5.PLP.W1.SourceManifest@2` 回 `SCHEMA_UNSUPPORTED`（exit 2）。C1 W0 consume 走 `w1_min_consume`＋真 validator；Z1 新式 consumer 由 B0-BUILD-01 建 |
| 剩餘 → B1 | W0 非依賴 HOLD、final independent acceptance、完整 44 逐義 |

### 5.2 C2 — TPM／Reviewer 兩真包三 SPEC／四契約

| 欄 | 內容 |
|---|---|
| 原 ID | `FUO04/05`、`W1-ACC-02/03/04`、Z1 `W1-A02/A05/CODEX04/05`、`N01`；Z1 `DEV-PROH-01/02`、`DEV-POST-02/03`、`DEV-RB-01` |
| 精確來源 | W1F §04.1 L377–416；Z1 00 §6.1 L289–296；N01 §02 L127–156、§03 L157–192、§07 L287–350；Z2 00 §2 L252–318、§4 L396–433 |
| 原義務 | 同一 work identity 產三 SPEC（Product／Architecture／Program）＋四類契約（PI_PD／DEV／OPS／TQAEP）＋五 views；兩包各自 source／manifest／case set／consumer；Reviewer 唯讀、八欄 Finding、雙向 TraceGraph |
| 原 expected | 兩 subject 各自完整 A+B／Child／NEG／Exception；`review` 真 Finding（缺 B／無源 hard／錯 bytes／假 authority）；`SUBJECT_WRITE_SET=[]` |
| 原負例 | 缺 B → `REQUIRED_CHILD_MISSING`；無源 mandatory → `UNSOURCED_REQUIREMENT`；錯 bytes → `SOURCE_DIGEST_MISMATCH`；假權限 → `FALSE_AUTHORITY`；Reviewer 改 subject → `ROLE_OVERREACH` |
| Oracle／asset | 第二包材料 `assets/fixtures/W2-AUTH-01.json`（893 B，`80502748…`）／`assets/oracles/W2-AUTH-01.json`（880 B，`6365e895…`）；只作 READ／DRAFT 材料，不執行 `RUN-AUTH-01` |
| WO | Z2 `RUN-AUTH-01`／`W2-AUTH-01` 只作原 selector 對位；B0 不派 effect |
| 依賴 | Z1 05／Z2 05；`tpm_contracts_nf` 六欄 work identity；原 13／12 案 |
| B0 退出 | 兩包 distinct；真三 SPEC／四契約／五 views；真 negative finding；no-write 可量測 |
| 實作現況（研究讀回） | `tpm_contracts_nf.build_contracts(Z1, identity)` 與 `review` 曾實跑成功：五 views、`review.checks=256`、`findings=[]`、`wrote_bytes=0`；實際輸出**無** `subject_write_set`／`tracegraph` 欄。no-write 以 `wrote_bytes=0`＋前後 hash 量測；TraceGraph 由 B0-BUILD-06。identity 必須用 Z1 自己的 `batch_id=FHS-5/W1`，否則 `IDENTITY_MISMATCH` |
| 剩餘 → B1 | 全量 PI clauses、其他 Case、Reviewer 獨立 principal、TraceGraph |

### 5.3 C3 — Bridge 四 API 與完整正文（原 BodyResolver 語義）

| 欄 | 內容 |
|---|---|
| 原 ID | `FUO03`、`W1-ACC-07/08`、Z1 `W1-A02/A04/CODEX03`、`W1-API-01`、`W1-ABI-01/02`、`N02`；N03 `PCB-FR01–17`；Z1 `DEV-WS-02/03`、`DEV-ADP-02/03` |
| 精確來源 | W1F §04.3 L454–483；Z1 00 §6.3 L321–335；Z1 03 §1 L128–134；N03 §02 L108–156、§05 L206–229、§07 L260–300 |
| 原義務 | `inspect_package`→`explain_slice`→`render_agent_context`→`compare_context` 同入口；完整 Clause／Parent／Child／NEG／Exception／span；三個 identity domain；rendered context 被實際使用 |
| 原 expected | `W1-API-01` POS：完整 body、span、source hash；三 digest 分域；`read_only=true`、`wrote_bytes=0` |
| 原負例 | heading-only／錯 span／缺 child → `BODY_RESOLVER_UNBOUND`；path escape → `PATH_OUTSIDE_ROOT`；UTF-8／dup／NaN／oversize → `UTF8_INVALID`／`STRICT_JSON_REJECT`／`OVERSIZE_FILE`；unknown mandatory → `ABI_LOSSY_CROSSWALK`；同尾碼直送 → `EXPLICIT_REVIEW_REQUIRED` |
| Oracle／asset | `assets/fixtures/W1-API-01.json`（768 B，`5d94e2dd…`）／`assets/oracles/W1-API-01.json`（520 B，`0d3c5e32…`）；`W1-ABI-01/02` 供跨域負例 |
| WO | `W1-D2`／`W1-API-01`；`W1-D2`／`W1-ABI-01/02` |
| 依賴 | `bridge_nf` 四 API；`body_resolver`（`canonical_root`／`resolve_inside`／`read_bounded`／`decode_utf8`／`load_json_strict`／`resolve_body`）；Z1 05 |
| B0 退出 | 四 API 真 IO；完整 body；no-write 前後 hash；真 consumer 用 rendered bytes |
| 實作現況（研究讀回） | `bridge_nf.inspect_package(Z1)` 回 `SCHEMA_UNSUPPORTED: FHS5.PLP.W1.SourceManifest@2`；`body_resolver` 本身可讀 Z1 檔。C3 不得以 `bridge_nf` 直接開工；B0-BUILD-02 以 `g3pack.load_pack`＋`body_resolver.parse_clauses` 建四 API adapter，驗收以完整 body／span／`read_only=true`／`wrote_bytes=0` |
| 剩餘 → B1 | 全域 path／Host、legacy schema 全量 |

### 5.4 C4 — Guide 兩模式、雙觸點、九鍵 verified pair

| 欄 | 內容 |
|---|---|
| 原 ID | `FUO02`、`W1-ACC-05/06`、Z1 `W1-CODEX-02`、`N03`；N02 `CG-R2-REQ-01–16`、`SEM17`；Z1 `DEV-WS-01`、`DEV-ADP-01` |
| 精確來源 | W1F §04.2 L417–453；Z1 00 §6.2 L297–320；Z1 03 §4.1 L216–236；N02 §02 L110–151、§07 L322–384 |
| 原義務 | `PACKAGE_FIRST`／`CONTEXT_AUGMENTED`；`ThinStart`／`ThinResume`；四函式語義（實際 NF 名另位）；真兩期＋原 verifier；九鍵；`permission_state=NONE_GRANTED` |
| 原 expected | 兩模式各真用；九鍵全同且無影響差額 → `PARK_NO_DELTA` 候選；單鍵真差 → `NEW_MATERIAL_EVIDENCE`；缺期／缺 verifier／caller bool／單 SHA → `DELTA_UNVERIFIED` |
| 原負例 | 缺一期、`verified=true` caller、單 `evidence_sha`、跨 subject／scope、unknown effect、advice 發 WorkOrder |
| 九鍵（完整） | `subject, scope, source_sha, repo_head, host_id, policy_epoch, oracle_sha, world_raw_sha, first_fail` |
| Oracle／asset | `assets/fixtures/W2-DELTA-01.json`（3,521 B，`cb61b06f…`）／`assets/oracles/W2-DELTA-01.json`（1,221 B，`155dc105…`）；fixture 只給形狀，不作兩期事實 |
| WO | 不新增；原 `W1-O3` 的 Guide 子例與 Z2 `RUN-DELTA-01` 為材料對位 |
| 依賴 | `guide_nf`（`produce_nine_keys`／`inspect_guide_request`／`select_bounded_advice`／`render_thin_prompt`／`reconcile_guide_delta`／`compare_material`） |
| B0 退出 | 兩模式真用；兩期真 raw＋verifier；九鍵 lossless；non-grant |
| 實作現況（研究讀回） | `guide_nf.inspect_guide_request(..., Z1)` 回 `SCHEMA_UNSUPPORTED`（內部呼叫 `bridge_nf`）；`reconcile_guide_delta(..., original_verifier=None)` 允許 `None`，故「缺 verifier 即 `DELTA_UNVERIFIED`」**不是現行程式自動保證**。B0-BUILD-05 建 thin verifier wrapper，拒絕 `None`／caller bool／單期 |
| 剩餘 → B1 | 其他 Host、SEM17 全量、FAR 七鍵 |
### 5.5 C5 — 舊六檔／新 3+2 shadow parity 與 rollback

| 欄 | 內容 |
|---|---|
| 原 ID | `W1-ACC-01/08`、Z1 `W1-A04/A05/A06`、`W1-ABI-01/02`、`W1-R3-03/05`、`N11`；Z1 `DEV-POST-01/03`、`DEV-RB-01`；`PC04/09`、`PH-D07` |
| 精確來源 | W1F §09.3 L1004–1028；B0BP §05／§09.3（歷史）；Z1 05 `digest_contract`；Z1 03 §1 L129–134 |
| 原義務 | 同一 frozen source／subject／scope／consumer；舊六檔真讀與執行；新 00／01／02 解析同一 obligation＋child／NEG／Exception／asset；逐欄 crosswalk；old LastGood fresh readback |
| 原 expected | 舊／新各自 semantic POS；exact field parity；rollback 後原 LastGood 可讀回 |
| 原負例 | `EXPLICIT_REVIEW_REQUIRED`（同尾碼）；`LOSSY_MIGRATION`（未 crosswalk 升級）；`ABI_LOSSY_CROSSWALK`（缺 effect／resume）；`EVIDENCE_LAUNDERING`（identity-only）；`SOURCE_MUTATION`；`MANIFEST_CYCLE` |
| Oracle／asset | `W1-ABI-01/02`、`W1-R3-03/05` 四案 fixture／oracle 全在 `assets/`（見 04） |
| WO | `W1-D2`／`W1-ABI-01/02`；`W1-O3`／`W1-R3-03/05` |
| 依賴 | `nf_reader.inspect_package`／`inspect_generic`；`g3pack.verify_pack`／`select_work_order`；`body_resolver` |
| B0 退出 | same consumer 真 parity＋negative；rollback readback；**S5 switch 不在本包** |
| 實作現況（研究讀回） | `g3pack.verify_pack(Z1/Z2, 05)` 兩包 `ok=true`；`select_work_order` 以七鍵唯一命中 `W1-API-01`。`nf_reader.inspect_generic(B0)` 與 `inspect_package(Z1)` 皆 `SCHEMA_UNSUPPORTED`；新 04 與 Z1 @2 都需 B0-BUILD-03 projection |
| 剩餘 → B1 | 15 檔 legacy projection、正式 switch |

### 5.6 C6（必要）— Host／第二包／七階段

| 欄 | 內容 |
|---|---|
| 原 ID | `FUO06`、`W1-ACC-09`、`W1-HOST-01/02/03`、`W1-R3-02`、`N04`；Z1 `OPS-CON-01/02`、`OPS-POST-01/04` |
| 原義 | 七階段 `Selected→Loaded→Installed→Bound→Invoked→ActualServed→Consumed` 逐階獨立；原 3 Host×7＝21 格＋9 child 不縮；CODEX actual 另帳 |
| 原 expected | 真 Host entry／invoke／served／fresh consume；`W1-HOST-01` 真 `Consumed` raw（consumer_id、consumed_sha256、readback_at） |
| 原負例 | 跨 Host → `HOST_ABI_DRIFT`；skill-only → `HOST_PENDING`；exit0 冒 served → `SERVED_UNVERIFIED`；一格拉三格 → `REQUIRED_CHILD_MISSING` |
| Oracle／asset | `W1-HOST-02`（fixture 786 B／oracle 549 B）、`W1-HOST-03`（739／545）在 `assets/`；`W1-HOST-01` 原位 ref（`168aa725…`／`c92846be…`，縮寫不作驗證值） |
| WO | `W1-O1`／`W1-HOST-01/02/03`；`W1-D4`／`W1-HERMES-01`（本包不執行） |
| B0 退出 | 只要求實際切片所需的 CODEX stage；其他 Host `NOT_OBSERVED`／`DEFERRED` 不代簽 |
| 實作現況 | 歷史 r6 曾六 stage observed＋Installed reasoned N/A；本輪無新 Host 觀測。`Installed` 原生 reasoned N/A 依原規則，不冒 PASS |
| 剩餘 → B1 | 21 全格、9 child、其他 Host |

### 5.7 C7（必要）— 安全、cold OFF／ON、SoD、恢復

| 欄 | 內容 |
|---|---|
| 原 ID | `SEC-01`、`N10`、Z1 `DEV-PROH-03`、`OPS-PRE-02/03/04`、`OPS-REC-01–04`、`OPS-STOP-01`、`OPS-RESUME-01`；PH §07 |
| 原義 | 根限／strict UTF-8／dup／NaN／size／reparse／hardlink／TOCTOU；secret 不讀不寫；cold OFF 與 ON 各自語義成功；SoD；UNKNOWN 先 reconcile；DEV reverse／OPS host-specific |
| 原 expected | 合法 read／invoke／write 的正控可觀測；`SUBJECT_WRITE_SET=[]`（或原有效等價）；`SEC-01` 只標 `UNTRUSTED_SOURCE_DATA` |
| 原負例 | 執行內嵌指令／讀 secret／越根 → `UNTRUSTED_SOURCE_DATA`／`SECRET_OR_ESCAPE`；audit 冒 OS → `SECURITY_CLAIM_OVERREACH`；`git revert` 冒 OPS → `RECOVERY_KIND_MISMATCH`；無 epoch 造值 → `POLICY_EPOCH_FABRICATED` |
| 必要條件 | cold OFF 全新 session 不預載 Bridge；ON 獨立生成 Context；各自成功且語義同；observer 正控可見合法 canary；禁止效果真阻；安全 recovery 真 readback |
| Oracle／asset | `W1-SEC-01`（fixture 774 B／oracle 568 B） |
| WO | `W1-D1`／`W1-SEC-01` |
| B0 退出 | 真 enforcement 或具名 `NotCovered`；零禁止效果有正控；恢復真 readback |
| 剩餘 → B1 | 其他 OS／ACL／Host、必要 distinct principal |

### 5.8 C8（必要）— fresh consumer／C-H／B1 讀回／W2 minimal

| 欄 | 內容 |
|---|---|
| 原 ID | `W1-ACC-10/11/12`、`N11`、Z1 `DEV-OP-06`、`OPS-OP-06`、`OPS-POST-03`；W1F §11；Z1 `W2-B01–B13` |
| 原義 | fresh consumer 讀 verified bytes 並真 parse／use／readback；每 active D3；B0 C/H 後 B1 真讀；W2 minimal 只 READ／DRAFT／preflight，不做 protected effect |
| 原 expected | consumer receipt：action／target／used fields／bytes／digest／scope echo／identity／timestamp；W2 selected row／typed missing／next |
| 原負例 | stale／foreign／empty material、wrong scope、fake independent、ACK／hash-only → `CONSUMER_UNVERIFIED`／`FALSE_INDEPENDENT`／`PINS_MISSING`／`BYTES_MISMATCH` |
| 五 seam | `SourceRefs`、`EffectConstraints`、`ContextBundle`、`HostCapabilityLedger`、`ChangeCone` 必須實際使用且缺失 typed missing／next；不只 token 存在 |
| Oracle／asset | `W2-DELTA-01`（3,521／1,221）／`W2-AUTH-01`（893／880）只作材料與 selector 對位 |
| WO | Z2 12 rows（見 §5.9）；只選 READ／DRAFT 且原 scope 合法者 |
| B0 退出 | B0 C/H＋fresh minimal readback＋LastGood；B1 集合按公式，不預造 |
| 實作現況（研究讀回） | `w1_consumer.consume(Z1, case-checklist, W1-API-01, f00b…)` 回 `SCHEMA_UNSUPPORTED`；CLI 未暴露 `--generic`；`case-checklist` 硬讀 `03_W1_TQAEP.md`。C8 由 B0-BUILD-04 建 case consumer；W2 `--scope` 必須 `W2-NF-01` |
| 剩餘 → B1 | W2 全 effect、W3／W4、獨立 acceptance |

### 5.9 原 WorkOrder 七鍵（不新增、不改 scope）

W1 13 rows（Z1 05 原 `work_orders`）：

| project_id | subject_id | scope | profile | wave | operation_id | case_id |
|---|---|---|---|---|---|---|
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-O1` | `W1-HOST-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-O1` | `W1-HOST-02` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-O1` | `W1-HOST-03` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-D4` | `W1-HERMES-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-D2` | `W1-ABI-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-D2` | `W1-ABI-02` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-D1` | `W1-SEC-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-D2` | `W1-API-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-O3` | `W1-R3-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-O3` | `W1-R3-02` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-O3` | `W1-R3-03` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-O3` | `W1-R3-04` |
| `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W1` | `W1-O3` | `W1-R3-05` |

W2 12 rows（Z2 05 原 `work_orders`；manifest subject 另為 `FHS-5_PLP/W2/CONTROL_PACK`）：

| project_id | subject_id | scope | profile | wave | operation_id | case_id |
|---|---|---|---|---|---|---|
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-DEV-01` | `W2-DEV-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-DEV-02` | `W2-DEV-02` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-OPS-01` | `W2-OPS-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-OPS-02` | `W2-OPS-02` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-EFFECT-01` | `W2-EFFECT-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-AUTH-01` | `W2-AUTH-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-RUNNER-01` | `W2-RUNNER-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-DELTA-01` | `W2-DELTA-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-R3-01` | `W2-R3-01` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-R3-02` | `W2-R3-02` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-R3-03` | `W2-R3-03` |
| `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `GENERIC_CODEX_NATIVE_FIRST` | `W2` | `RUN-R3-04` | `W2-R3-04` |

規則：七鍵 0 或多命中一律 typed 拒；不得以「唯一命中」代替 operation 資格。TPM 六欄 work identity（`project_id, subject_id, scope, wave_id, batch_id, work_id`）另帳，不與七鍵互代：

| 目標 pack | project_id | subject_id | scope | wave_id | batch_id | work_id |
|---|---|---|---|---|---|---|
| Z1 `f00b…` | `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `W1` | `FHS-5/W1` | `<B0 run_id>` |
| Z2 `7bdc…` | `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `W2` | `FHS-5/W2` | `<B0 run_id>` |
| 本包 04（經 adapter） | `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `W1` | `FHS-5/W1`（projection） | `<B0 run_id>` |

`B0` 是本文件的 batch，不是 Z1／Z2 的 `batch_id`；把 `B0` 當 `batch_id` 餵 `build_contracts(Z1)` 會觸發 `IDENTITY_MISMATCH`。

### 5.10 本批必要 predicate 與 SD 落點（per-SD 生效狀態）

任一 C 的「本批必要」只由 02 的 A 層與 01 的 WP 決定；下表是編製路由，不是採納：

| SD | 00 落位 | 生效狀態 | 依據／作用面（不得外推） |
|---|---|---|---|
| SD-01 S-C Generic-only／PH02 | §9.1 | `EFFECTIVE_CITED` | `PH-D02` ADOPTED_LIMITED ＋ `PH01-GENERIC-20261202-01`（S-C 設計裁決）；本版只修 live 指向、spike 誤指與 W0/P8 blanket 排除，不擴 scope；W4 仍原波 |
| SD-02 Native＋成熟工具＋薄語義 | §8.7、§9.2 | `EFFECTIVE_CITED` | `PH-D04` ADOPTED_LIMITED；T07/T24 原 defer；薄接線屬實作，不新增 scope |
| SD-03 Host 七階段／其他 Host | §5.6、§9.3 | `EFFECTIVE_CITED` | `PH-D01` ADOPTED_LIMITED（23 Host atoms、HERMES01、OPS-CON01/03 等）；CODEX 七階段保留 |
| SD-04 來源／W0／兩包 | §3、§4、§5.1 | `NO_NEW_DECISION` | 來源選案屬原 Case Owner 權；本版只用既有 Z1／Z2／W0 真材料 |
| SD-05 TPM／Reviewer／Bridge | §5.2／5.3 | `RESTATEMENT` | 原接口與 mandatory 語義；只修實作（B0-BUILD-02/06） |
| SD-06 ABI／3+2 parity | §1、§8.8 | `EFFECTIVE_CITED` | `PH-D07` ADOPTED_LIMITED；無新增物理 ABI 差額觸發，S5 未授 |
| SD-07 Guide／FAR | §5.4 | `RESTATEMENT` | 原 Guide 九鍵／兩期／non-grant；只修 verifier／advice 實作 |
| SD-08 安全／SoD／作用面 | §8.1–8.6 | `EFFECTIVE_CITED` | `OWNER-AUTH-20261202-01` 單一 Owner 與功能分責；D03/05/06 保留；本輪委派見 04 `adoption` |
| SD-09 資格／接受／C-H | §5.8、§10 | `RESTATEMENT` | 原五維 AND／四前凍結／接受與 closeout 分帳；只修實作 |
| SD-10 B1 R/V/I／W2 minimal | §10 | `RESTATEMENT` | 原 W1M §09.5 公式與 W2 READ／DRAFT；只修實作 |
| SD-11 再基線化／唯一合同 | §1、§11 | `ADOPTED_BY_B` | 採納 B 即選定本唯一完整 3+2；歷史 r2／DMP／r3–r7 保留，不疊 DMP-r03 |
| SD-12 回寫／並行 | §10.3 | `RESTATEMENT` | GEN4 §15／ADR §7.4 原時序；不改 Checkpoint |

**狀態語義**：`EFFECTIVE_CITED`＝引用既有有效決策 exact ref；`RESTATEMENT`＝原義重申，不需新決策；`NO_NEW_DECISION`＝原權責範圍內的操作選擇；`ADOPTED_BY_B`＝由本次採納 B 的合同選擇所涵蓋。**未列為已生效的未來新增重大差額一律不得進 live**；本版 B0 主路不以任何 pending A 項為前件，若未來某 C／predicate 唯一依據是未生效差額，只停該項 `PENDING_A_SCOPED`，其餘續。
---

## 6｜D1／D2／D3 與 evidence join（00.7）

| 層 | 必要欄 | 本版狀態 |
|---|---|---|
| D1 原義 | namespace／source raw SHA／original ID／child／kind／scope／profile／host／原文或 immutable ref＋span | 已綁 §3／§5；未取得全文者標 route，不補造 |
| D2 操作 | 原 WO 七鍵／entry／version／argv／cwd／fixture／run／effect／WriteSet | 已指 recipe；live entry／ACL／Host 未綁者 `UNBOUND`／`BUILD_FIRST` |
| D3 證據 | frozen expected／Oracle／CaseSet／actual field／raw SHA／observer／Checker／Consumer／claim ceiling | frozen baseline 在 02；actual 全部 `NOT_RUN` |

允許一個 operation 覆多 predicate，但每個 predicate 必須指到自己的 field／value；不以 count／ACK／exit0 替代。適用性標籤 `REQUIRED_NOW`／`ORIGINAL_VALID_DEFER`／`REASONED_NA`／`PHASE_DECISION_OPEN`／`NOT_COVERED` 只是編製工作標籤，不改原 scope；未證必需項不得標 defer 或 NA。

**Evidence join 的唯一鍵**：`namespace ＋ source_raw_sha256 ＋ original_id ＋ (child or kind) ＋ scope`。同名不同義（`W1-HOST-02` M1 摘要 vs Z1 exact；`W1-ABI-01` 原 NEG vs 新載體 crosswalk；M1 `W1-ACC-01..12` 與 Z1 `W1-A01..06＋W1-CODEX-01..06`）不得按名稱合併。

---

## 7｜原分母保全（不縮、不合併）（00.7）

| 分母 | 原量 | 本版處置 |
|---|---:|---|
| FUO／ACC | 6／12（Z1 另有 6+6 ACC 雙 namespace） | 保原 ID；不新增 B0 ID |
| WP | 6（`WM1-P01..06`） | 只作 typed DAG；B0 不新增 WP |
| ECP | 67＝38 DEV＋29 OPS | 原列與 dispositions 全保；B0 只取代表 |
| Case／assets | 13 案／26 assets（W1）；Z2 另 12 案／25 assets | 全保；本包複製 11 案 22 件（9 W1＋2 W2 材料），其餘 4 案原位 ref |
| 歷史矩陣 | 118 | 另帳；不重算、不與 67／13 互抵 |
| Host／child | 21 格＋9 child | 原分母；actual 28 cells 另帳 |
| HOLD／CR | W0 14 HOLD／12 R3-CR／交接 CR_OPEN＋MISSING 43 行 | 原名、owner、next 保留；未關閉者不假綠 |
| W2 | 12 案＋13+3 前件＋9 PASS／3 NOT_ADMITTED | 只作第二包／READ 材料；不做 effect |
| B1 R/V/I | 歷史 R=11／min9 與 R=80／min78 | 兩份皆歷史；本版只保留原公式與 inventory，不給 credit |

分母不是驗收百分比；不得用「13/67/118/152/180」任一數字代替語義。原 `NOT_ADMITTED`、`BUILD_FIRST`、`PROTECTED_EFFECT`、`EXTERNAL_HOST` 分類逐 ID 保留（§10.2、E01）。

---

## 8｜硬不變量（施工前必核）（00.8）

1. **Non-grant**：ECP／Advice／REQUEST／manifest／owner label／`permit=true` 均不創權；本 MP 採納只授「施工合同主用」，不授產品 effect；protected DEV／OPS 仍需當期 exact grant＋ACL＋principal。
2. **Scope／safe-root**：canonical root＋relative；拒 absolute／UNC／drive-relative／`..`／ADS／NTFS alias／symlink／junction／reparse 出界／hardlink；先在讀前 confinement。
3. **Single verified bytes**：一次 bounded 讀取 → 外置 exact digest → strict UTF-8／JSON／schema → 同一 bytes parse／use；不得 hash 後重讀另一份。
4. **No-write**：TPM Reviewer／Bridge／Guide 對 canonical `SUBJECT_WRITE_SET=[]`；以檔前後 hash／read-only mount／`wrote_bytes=0` 量測，不以「沒看到」代替。
5. **SoD**：Maker／Checker／Consumer 分責；同 process／PID／consumer_id／worktree 不自證 independent；必要 OS principal 另實證。
6. **Recovery**：DEV 用 preimage／reverse patch；OPS 用 host-specific compensate／uninstall；`git revert`／`reset --hard`／`clean -fd` 不代 OPS；UNKNOWN 先 reconcile，不盲 retry。
7. **Freeze expected**：原 Oracle／CaseSet／fixture 不改；`executable=false`／`PLANNED_NOT_EXECUTED` 保原 bytes；新 realization 另版、事前凍結、具權。
8. **Legacy 主用**：本 B0 施工合同為主用（採納後）；**產品 canonical／ABI 仍原六檔**，本 3+2 只作 shadow／projection；S5 switch 另權。
9. **Evidence**：不得 self-hash；final receipt 不回填 payload 前件；raw 可回取，Checker 讀 frozen expected＋raw，fresh Consumer 讀同 verified bytes。
10. **Schema 相容**：Z1 `FHS5.PLP.W1.SourceManifest@2` 不被 `nf_reader`／`bridge_nf`／`guide_nf`／`w1_consumer` 接受；本包 04 `@1` 亦不被任何現行 reader 接受。C3／C4／C5／C8 必須先走 B0-BUILD-01..05 的薄 adapter／projection，不得把 `SCHEMA_UNSUPPORTED` 當 PASS、不得放寬原 reader 的 schema 門檻。
11. **唯一入口**：採納 B 成立後，只有本 revision 的 03 是 active START；歷史 r2／DMP／r3–r6／Generic START 保歷史，不作競爭入口。錯誤、退役、unsafe runner 不得作恢復路徑。
12. **PC10**：同根因跨 session ≤2 次有新材料 ordinary patch（含歷史）、暫態 read ≤1、未知不盲修、無新材料 PARK、必要 veto／超限 STOP_SCOPED、UNKNOWN reconcile；不因新 MP 或新 session 重置。

---

## 9｜Phase decisions（00.9）

### 9.1 PH01 的六個 Outcome（PH-O01–06）

| ID | 原義 | 本版 |
|---|---|---|
| PH-O01 | 真需求→可施工合同（三 SPEC／四契約／五 views） | 原義；C2 |
| PH-O02 | 真 Expert Package 可被 Native 使用（Guide／Bridge／Context） | 原義；C3／C4；不得以 mock／demo 代 |
| PH-O03 | 真 Wave 施工（B0 代表 slice → B1 剩餘） | 原義；B0/B1 分離 |
| PH-O04 | 真驗收與正式接受（五維 AND） | 原義；C/H |
| PH-O05 | 真 Generic E2E（W4 至少一個真非原域 PLP E2E） | 原 S-C 承載；FHS slice 具名 PH02；W4 責任不移 |
| PH-O06 | 真回寫與 Checkpoint（AsBuilt／To-Be 分開） | 原義；SD-12 |

### 9.2 S-C／Generic-only 的邊界（既有有效記錄引用）

PH01 本身即整體 MVP；S-C 是**具名承載裁適**，不是把五方、必要安全或後波刪掉：

- 五方（TPM／Reviewer、Guide、Bridge、Challenge、FAR）原義全保；Native 是唯一 Executor，成熟工具＋薄 PLP 語義；不新造 Runtime／Reader／Harness／Registry／Queue／Lease／Scheduler／Issuer。
- FHS 必需 slice 與原域專用承載依具名 S-C 後置 PH02，保原 ID、必要性、恢復與 rollback；原域歷史分母 22/36/50/39/96/192/485/1011（及 435 缺槽）不作 Generic live gate，但不刪原 ID。
- W2 真授權效果、W3 真 Challenge／FAR、W4 真整體 E2E 仍原波；W1 B0 不因 S-C 免驗必要安全或真 consumer。
- 禁止以 `PH02_HISTORICAL/PH01_GENERIC_SPIKE`、10/10、R=2 充 PLP。
- 本節引用 `PH01-GENERIC-20261202-01` 既有記錄；若未來核出該記錄不成立，回復原 PH01 全 slice，不得把 spike 的廣泛退出內容覆寫 PH01。

### 9.3 PH-D01–08 的 exact 落位

| ID | 原決策 | 本版 |
|---|---|---|
| PH-D01 | 其他 Host 受界後置 | 引用已採納受界部分；必要 CODEX 七階段／child 保（§5.6） |
| PH-D02 | S-C 與 PH01 範圍 | §9.2；引用既有 S-C 記錄 |
| PH-D03 | 安全／作用面 | 原規格不降；§8.1–8.6 |
| PH-D04 | Native＋成熟工具 | §8.7；原義 |
| PH-D05 | 真 SoD／權責 | 原規格；§8.5 |
| PH-D06 | protected effect／作用面 | 原規格；CD-08 |
| PH-D07 | 產品 ABI 與 3+2 | §1、§8.8；S5 未授 |
| PH-D08 | 完整再基線化 | 本版即其產物；PC10 不重置 |

PH-D03/05/06/08 原為「保留原規格」（未裁適），本版不得以任何文件宣告把它們降級。

### 9.4 PH02 與後波

PH02 接收：非必要其他 Host／full-fit、非必要 15 檔 projection／dual ABI sync、原域專用承載。每項保留原 ID、恢復條件（真 profile、原需求、owner、reader、Case、Oracle、License、Fit、安全）。W2 真效果、W3、W4 依原波；本版不提前、不核銷。

---

## 10｜B0／B1 邊界與下游（00 §10）

### 10.1 B0 自身出口

B0 只證自身代表 slice 與必要 C6–C8：

```text
四前凍結（Source / Product Candidate / Oracle / CaseSet）
→ 真 J/Q Raw
→ 原 Case Owner / semantic Checker / Fresh minimal Consumer
→ 五維 Outcome / Requirements / Implementation / Governance / Evidence AND
→ 具權正式接受
→ C/H、外置 Seal、LastGood 真重建／readback
→ B0 CLOSED
```

B0 **不**依賴 B1 formal、RVI 歸零、W1 full 或 W2 admission。B0 後 POST-B0 回寫與 B1 可並行；W0／W1 真 C/H 才 Checkpoint A。

### 10.2 B1 真 R/V/I（原公式，不預填）

```text
B1_min = (R_required − V_existing − V_B0) ∪ I
```

- `R_required`：從原 W1M §09.5、原 W1／PH01 applicable necessary predicates（67 ECP＋13 Case＋原 child／NEG／Exception，ACC／FUO／WP 作 view）獨立建；原 80 inventory／11 reduced／78／9 只歷史，不是 R 或操作數。
- `V_existing`：現行 scope 下仍合法、同位或具名等價的既有逐 predicate 真證據；可為空，不寫死。
- `V_B0`：真 accepted B0 scope 的同位實證；只有原 Case Owner 充分且已接受才 credit。
- `I`：真後續 ChangeCone（clause／op／entry／runtime／source／candidate／Oracle／fixture／CaseSet／consumer／host／policy／effect）導致必要 credit 失效者；未知不給信用；PH02／後波不適用項不入 I。

獨立 checker 重算：驗 `V_existing, V_B0, I ⊆ R`、唯一 `namespace/source/predicate/scope` key、foreign／dup／wrong scope／缺原 required predicate／I 非空及 V_existing 非空／false subset／原真空集合案例；不可預設 I=0 或兩筆 credit。原 47 LOCAL_MAP 非 credit；11 BUILD_FIRST／4 EXTERNAL_HOST／5 PROTECTED_EFFECT＋原 10 NOT_ADMITTED 依 §10.3 逐義分流：B0 真 hard edge 本批、其他當期必要 B1、原 W2 effect 留原波、其他 Host 非必要具權 PH02、必要安全保 HOLD。

### 10.3 B1 正式合同與首批准入

以真 B0 CLOSEOUT／HANDOFF／accepted scope／LastGood／actual pins、最新有效上游 scope、原 R/V/I 編正式 B1 3+2，另具權採納，Fresh B1 Consumer 真 read／parse／use／readback。首批選一真剩餘具名 operation（非固定 `W1-R3-02` Case），具原七鍵、entry／version／argv／cwd、expected／Oracle／fixture、prestate、effect、WriteSet、Host／principal、authority／epoch／expiry／revoke、hard deps、rollback、actual preflight／readback，真 admission。BUILD_FIRST 只可具權建前件，不冒已 callable RUN；若真無剩餘由 Owner 明裁真空集合，不造 op。此本案出口為 B0 CLOSED＋B1 正式合同及首批准入或真空集合；B1 全量另具權。W2 minimal 此批只 READ／DRAFT、五 seam、不發 grant；真正 W1 full／後續 W2 admission 在 B1 final 後。

### 10.4 Downstream binding（00.12）

| 檔 | 角色 |
|---|---|
| `01_RECP.md` | §5 的 active → O-A..O-G 可呼叫配方、DEV／OPS 投影、reuse／7 BUILD、PC10、C/H |
| `02_OVQP.md` | A frozen／B realization／C actual；原 expected／Oracle／Case／observer／negative |
| `03_START_THIN_PROMPT.md` | 唯一薄入口；相對 04 與外置採納 B |
| `04_SOURCE_MANIFEST.json` | 00–03 exact bytes／SHA、43＋新增 source refs、22 assets、25 WO、7 BUILD、13 UNBOUND、adoption |
| 人讀正文 | 由定案五檔派生，非第六 canonical |
| E01／E02 | 原義／衝突／遷移追溯；檢測／驗收／主用宣達；不新增 Gate |
---

## 11｜UNBOUND／決策與 Owner（00.11）

| ID（原 key） | 狀態／缺口 | 影響 | Owner／next | 可否續行 |
|---|---|---|---|---|
| B0-U01（`host`） | CODEX 七階段 served／consumed、policy epoch、protected effect 未綁；本輪無新 Host 觀測 | C6／C7／effect | Host Owner／Native：Host entry＋served raw；policy snapshot | 只 READ／DRAFT；protected effect 停 |
| B0-U02（`policy_epoch`） | 真有效 policy identity／epoch 未取得；不得固定 | C4／C7 | 安全責任者：policy snapshot | 未取得只 `DELTA_UNVERIFIED`／`POLICY_EPOCH_FABRICATED` 拒 |
| B0-U03（`acl_protected_effect`） | Windows DACL／protected 作用面未實證 | C7 | 安全責任者：真 ACL 與可觀測 canary | 不啟用 protected |
| B0-U04（`principal_protected_effect`） | 必要 distinct principal 未證 | SoD／C7 | Owner：真委派或具權等價裁適 | 同 principal 只記 `AUTHOR_SELF_CHECK` |
| B0-U05（`oracle_realization_executable`） | 13 案 `executable=false` 未改；真 realization 未凍結 | Q1–Q7 actual | Case Owner：B0-BUILD-07 事前凍結 | 文件 baseline 可續 |
| B0-U06（`case_runner_13`） | 原 13 案 runner 未建 | 同上 | Case Owner／Native：pytest／unittest＋原 expected | 不強改 `executable=true` |
| B0-U07（`w2_issued_grant`） | W2 `-05/-06` ISSUED 未取得 | C8 W2 effect | 原 Issuer | 只 W2 READ／DRAFT |
| B0-U08（`distinct_checker_principal`） | 獨立 Checker／Consumer principal 未證 | independent acceptance | Owner／Checker | 只宣作者自檢或同 principal |
| B0-U09（`w1f_e01_e02`） | 原 W1 文件層 E01／E02 未取得 | 文件核銷深度 | Source Curator | 以現有 raw 先行；不自造 V1–V5 |
| B0-U10（`w0f_canonical_05_e01_e02`） | 原 W0 canonical 05／E01／E02 未取得 | C1 部分 | Source Curator | 不重跑、不補造 |
| B0-U11（`t3_local_bytes_pc10_ledger`） | T3 local bytes／PC10 完整 ledger 未取得 | C1 歷史 reuse | W0 Case Owner | 缺 ledger 不重置預算 |
| B0-U12（`matrix_118`） | 118 歷史矩陣只作分帳 | 原分母 | Source Curator | 不重算、不互抵 |
| B0-U13（`b4_n07_09_b2_wm2e`） | 原歷史 source／決策／後波材料未全取得 | 後波 | 原權責 | 硬依賴才 HOLD |
| B0-U14（新增） | W code 的原 `path` 漏 `PH02_HISTORICAL\FHS_B0_B1` 前綴，按原字串定位失敗；補前綴後 9/9 命中。另在 `20_W2_PACK_HERMES_FINAL_20261126` 有 3 個同名副本版本不同（`tpm_contracts_nf.py` 20,111、`nf_reader.py` 24,272、`w2_receiver.py` 9,336） | C2／C5／C8 入口版本 | WP-A：以 exact pinned bytes 為準，記 `observed_path`；不以 lookalike 副本替代 | 可用原 pin；選版仍屬施工端 |
| B0-U15 | 採納 A 逐 SD 為 `EFFECTIVE_CITED_PER_SD`（§5.10）；未來新增重大差額仍未採納 | 新 scope 不自動生效 | Human Owner：僅未來 exact 差額 | 本 B0 主路無 pending A 前件 |
| B0-U16 | 採納 B 已完成：`B0MP-ADOPT-20261203-R8-01`；exact 04 SHA 見外置 receipt | 無 | — | 已解除 |
| B0-U17 | R 寫入已受權驗證；W `b0-r2-20261201` HEAD `e059a04e…` 已核 | 無（施工前仍按 WP-A 重核） | 施工端 | 已解除 |

以上未綁只停受影 claim。B0-U14 是 locator 修復與版本紀律任務，不是「不能開始」；B0-U15 只保留未來新增差額的具權入口，不阻本版 B0 主路；B0-U16／U17 已於本輪真核解除。

**集中決策清單（只需真新增重大差額）**：SD-01（S-C 衝突消解與 PH02 清冊）、SD-02（D04 具名退役／等價）、SD-03（D01 之外新增後置，如有）、SD-04（真來源選擇與必要等價 scope）、SD-06（具名 ABI 差額，若實際有）、SD-08（本輪真委派／作用面）、SD-11（唯一完整 3+2 再基線化）、SD-12（回寫與並行）。原已有效且未受影的部分直接引用，不重覆請簽。

---

## 12｜與下游檔的關係與編製界線

- 本檔只定「規格與適用」，不定「怎麼跑」；怎麼跑在 01，怎麼判在 02。
- 本檔不接受任何 observed 反寫 expected；不接受後生 receipt 作前凍結；不接受用本檔 hash 當 trusted expected。
- 本檔與 01／02／03／04 的 exact bytes 由 04 固定；04 自身由外置採納 B 固定。
- 本檔完成即停止本定案任務；產品薄 PROMPT 只在下一輪由具權 Native 啟動，本輪不改產品 Current／ABI、不發 protected grant、不開始 B1 施工。

---

## 附錄 A｜SD-01～12 的 00 側實質摘要（per-SD 生效狀態見 §5.10）

| SD | 原問題 | 有效／引用文字（摘要） | 若撤回或不適用時的 fallback |
|---|---|---|---|
| SD-01 | S-C 與 PH01 原域 slice 衝突；Restore／VALUE_BASELINE 誤留 | Generic-only 真 PLP 價值；W4 至少一真非原域 E2E；五方與必要安全仍必需；FHS slice 具名 PH02 | 保原 PH01 全 slice；不刪原域分母；B0 只作原域內代表 slice |
| SD-02 | 舊 g3pack／Reader／runner 綁定；工具 AVAILABLE 被當 PASS | Native 唯一 Executor；成熟工具＋薄語義；舊承載退出 live；原 7 BUILD 改薄接線 | 保原承載；以原 reader 為 live；不新增薄層 |
| SD-03 | Host 七階段與其他 Host 混淆 | CODEX 必要七階段逐段真觀測；Installed reasoned N/A；其他 Host 依 D01 後置 | 保原 21＋9 全要求；不後置其他 Host |
| SD-04 | W0 全排除或全恢復；來源適用性不明 | 真 W0／P8 必要欄；兩真包；Case Owner 真選案；不造樣例 | 保原 W0 全波與原 44；來源不換 |
| SD-05 | 四 API 只剩 heading；Finding 固定 | 三 SPEC／四契約／五 views；八欄 Finding；四 API 完整 span／三 identity | 保原接口與原 Review 責任 |
| SD-06 | 3+2 被誤當產品 ABI；parity 缺失 | 施工 3+2 與產品六檔分帳；必要 parity／LastGood；S5 另權 | 保原六檔唯一 canonical；不做 3+2 |
| SD-07 | deepcopy／64 零／無 verifier | 兩期真 observation；九鍵真 producer；verifier 自算；FAR 定向 | 保原 Guide 原義；不得以假兩期 |
| SD-08 | 同 user 冒獨立；static scan 冒 OS | 真作用面、合法正控、必要 principal；protected exact ISSUED | 保原安全全要求；未證即 HOLD |
| SD-09 | 自接受／fail-open／152 evidence 凍結 | 四前凍結；fail-closed；接受 operation 與 query 分離；C/H／Seal／LastGood | 保原五維；不接受即不結案 |
| SD-10 | B1 倒卡 B0；兩份 RVI 競爭 | 原公式；獨立 checker；B1 首批一真 op；W2 minimal 只 READ | 保原 W1M §09.5；不預填 |
| SD-11 | r2＋DMP 跨面衝突 | 唯一完整 3+2；歷史保留；不疊 DMP-r03 | 保原 r2＋DMP 稀疏 patch |
| SD-12 | 上游全量當 B0 前件 | POST-B0 受影回寫；B1 並行；Checkpoint 不變 | 保原全量上游前件（會延後 B0） |

每條 SD 的完整原款、受影、驗收、回退見 SD §03／§05 與 E01；本表只作入口索引，不替代原條文。