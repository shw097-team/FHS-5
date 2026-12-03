# FHS-5_PLP_PH01_W1_B0-MP｜完整實質正文（人讀派生版）

`FHS5-PLP/PH01/W1/B0-MP` · `r8-adopted-20261203` · `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION`

> **本檔不是第六 canonical。** canonical 為同目錄 `00_ORSP_INDEX.md`／`01_RECP.md`／`02_OVQP.md`／`03_START_THIN_PROMPT.md`／`04_SOURCE_MANIFEST.json`。本檔由定案五檔 bytes 派生，供人讀；若有差異，以五檔為準。

> 本檔不含任何產品 PASS、B0 接受、C/H、B1 准入或採納宣達；採納狀態見 04 與 E02。

## 派生來源（exact pins）

| 檔 | bytes | SHA-256 | lines |
|---|---:|---|---:|
| `00_ORSP_INDEX.md` | 53929 | `2e2c94cde01c004243bc626034c187a443f78179a33a2228628a0cd7f40dd703` | 570 |
| `01_RECP.md` | 35838 | `6a0206bbd13cc9091895d8efc439838bc4617b0b7f203ba41f8fbf88147baadf` | 428 |
| `02_OVQP.md` | 27556 | `38a90c7b42de85e2fbd8c1a2a4bec62e2a1b9ae201732a266abf6c3e7f703129` | 349 |
| `03_START_THIN_PROMPT.md` | 6172 | `27dbf66fab4f0e11e71ce6caef740b8212e1130451f7c8e1be391845e36211e2` | 84 |
| `04_SOURCE_MANIFEST.json` | 66738 | 見外置採納／封存收據（不自 hash） | — |

## 目錄

- Part 00｜ORSP_INDEX（規格入口）
- Part 01｜RECP（施工配方）
- Part 02｜OVQP（A frozen／B realization／C actual）
- Part 03｜START_THIN_PROMPT（薄入口）
- Part 04｜SOURCE_MANIFEST（完整 JSON）
- 附錄｜資產清冊（22 件）

---

# Part 00｜00_ORSP_INDEX.md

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

---

# Part 01｜01_RECP.md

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

---

# Part 02｜02_OVQP.md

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

---

# Part 03｜03_START_THIN_PROMPT.md

# 03｜START_THIN_PROMPT — B0 真施工入口

`FHS5-PLP/PH01/W1/B0-MP` · `r8-adopted-20261203` · `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION` · 本檔為已採納（`B0MP-ADOPT-20261203-R8-01`）的唯一薄入口。

## MISSION

依已具權採納的唯一 `FHS-5_PLP_PH01_W1_B0-MP`（本 START 同目錄的 00／01／02／04），完成真 B0 qualification、formal acceptance、C/H／HANDOFF、LastGood，再依真 B0 C/H 建 B1 3+2 與首批真合法 operation admission。

本輪非 W1 full、PH01 full、protected W2、S5、W3／W4 或 Release。

## IDENTITY／READ

1. 從本 START 的相對 `04_SOURCE_MANIFEST.json` 與**外置採納 B**（`ADOPTION_RECEIPT_B.json`）的 exact pin，驗唯一 00／01／02／04 與 assets；採納 A 逐 SD 狀態見 00 §5.10，不是全包前置。
2. 驗當期 `revision／scope／identity／authority／validity`；不拼讀歷史 r2＋DMP 另派工，不把本 START 當第二真源。
3. 需要原 clause 時按 00 的 exact span 回 S／Z1／Z2；`工程方案_r4`、SD、升級藍圖只作按需研究，不常駐。
4. 原 expected／Oracle／CaseSet／fixture 不改；observed 不反寫 expected。

採納 A 的 `EFFECTIVE_CITED` 項直接引用 00 §5.10 的 exact ref；若某 predicate 唯一依據是未生效的未來差額，只停該項 `PENDING_A_SCOPED`，其他合法工作續。

## ROOTS／AUTHORITY

- `S`＝`C:\Users\user\Downloads\FHS-5`（唯讀）
- `R`＝`C:\Projects\Agent_Workspace\FHS-5_Workspace`（原產物根；2026-12-03 受權寫入已核）
- `W`＝由現地合法 worktree 核（歷史 `R\worktrees\b0-r2-20261201`／`g3-20261127` 只作 locator，不盲用）
- Z1＝`R\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY\FHS-5_PLP_W1_NATIVE_FIRST`（05＝`f00b4ee9…`）
- Z2＝同層 `FHS-5_PLP_W2_NATIVE_FIRST`（05＝`7bdc4a0a…`）
- Repo＝`shw097-team/FHS-5`；研究基線 HEAD `e059a04e…`，施工前重核

每次 actual identity 一次：核 HEAD／tree／branch／dirty／untracked、ACL、principal、policy epoch、Z1／Z2 05 SHA、本包 04 SHA；未取得即 `UNBOUND`；不改他人 dirty；不 force／main／secret／外送。

Case Owner／Checker／Fresh Consumer／Publisher 及必要 principal／ACL 真核；無權不操作。

## FIRST OPERATION（WP-A，不是舊 runner）

1. 核採納 B 的 exact revision／04 SHA／scope／有效期／rollback；未成立 → 停止產品施工，只 READ／DRAFT。
2. 核 S／R／W 與合法 WriteSet；建 fresh run root；記 preimage。
3. 核 Z1／Z2 05 與本包 04 的 `pack_files`／`assets`／`source_refs`；`source_set` 與 `pack_files` 分開。
4. 核 9 個 W code 的實際 bytes 與 04 pin（原 `path` 需 `PH02_HISTORICAL\FHS_B0_B1` 前綴）；不一致記 `VERSION_DRIFT`，不以 lookalike 副本替代（B0-U14）。
5. 載入原 PC10 failure ledger；未知預算不假設兩次。
6. 選本批最小必要 predicate（C1／C2 先行；C3／C4／C5／C8 先完成對應 B0-BUILD）。

**禁止**：直接執行舊 `run_b0`／`accept.py` 的常態入口、退役 g3pack live 路徑、未修的自接受／fail-open、以 `--help` 或 guessed entry 充 operation。

## EXECUTE

依 01 §3 的 WP-B／WP-C：

- J1（C1／C2、Q1／Q2）：W0 P8／handoff／44 checklist 真 parse／use／readback；兩真包三 SPEC／四契約／五 views；Reviewer 真 Finding；no-write 可量測。
- J2（C3／C6／C7、Q3／Q6／Q7）：四 API 完整 body／span／三 identity；rendered context 被真 consumer 用；cold OFF／ON 各自成功；CODEX 七階段逐段真觀測。
- J3（C4、Q4）：兩模式／雙觸點；九鍵真 producer；真兩期＋verifier；`permission_state=NONE_GRANTED`；FAR 只作定向。
- J4（C5／C7／C8、Q5／Q7／Q8）：舊／新 semantic parity；LastGood 真 restore／readback；Fresh Consumer；W2 minimal 五 seam（READ／DRAFT，零 protected effect）。

每個 predicate：同入口、同 candidate／Oracle／fixture／scope；negative 單變量；POS 先有合法正控；真 raw／digest／scope echo／consumer readback；不以 count／ACK／exit0／hash-only／`SCHEMA_UNSUPPORTED` 冒 PASS。

02 的 A frozen／B realization／C actual 同位；五維 AND；四前一後。

## PC10／STOP

`failure key = subject/scope/contract/predicate/root_cause/host/op`。同根因跨 session 最多 2 次有新材料的實質修補（含歷史）；暫態 read retry ≤1；UNKNOWN 先 reconcile；無 delta PARK／STOP_SCOPED；只停受影。

- source pin／scope／manifest 不符 → 停該 operation。
- `SCHEMA_UNSUPPORTED` → 停該 C3／C4／C5／C8，先建對應 B0-BUILD；不降 guard。
- `VERSION_DRIFT` → 停該 entry，重核實際 bytes／signature。
- path／secret／ACL／SoD 未證 → 停該 effect。
- Host 未觀測 → 停該 Host claim。
- W2 無 ISSUED → 只 READ／DRAFT。
- 同根因 2 次無新資料 → DMP／Owner。
- 採納 B 缺失／過期／撤回 → 全產品施工停。

## DELIVER

- B0 actual C/H：identity／authority、argv／cwd／version／exit／effect、D3 expected／observed／raw／observer、Checker／Consumer、POS／NEG／control、changeset。
- 五維 AND 真成立 → 原 Owner 正式接受；否則如實 `PARTIAL`／`BLOCKED`。
- C/H、外置 Seal（固定根、relative member SHA／size、不混 root／E、不自 hash）、LastGood 真重建／readback；fresh final readback；才 `B0 CLOSED`。
- B1：`B1_min=(R−V_existing−V_B0)∪I`；獨立 checker；正式 B1 3+2／採納；至少一真剩餘 operation 真 admission 或 Owner 真空集合。
- 如實記錄未完成／FirstFail／ChangeCone／owner／next／LastGood；合法 Publisher 才指定 branch 遠端 exact readback。

## DO NOT

- 不自授權、不預簽接受、不把 `permit=true`／ECP／Advice／manifest／owner label 當 grant。
- 不回填 observed 為 expected、不改 Oracle／fixture／`executable=false`。
- 不改 main／force／secret／外送；不新造 Runtime／Registry／Runner／DMP-r03。
- 不把 B1 full／W1 full／W2 admission 當 B0 前件；不復活舊 carrier 或合成 spike。
- 不把本 START 當作者控制包；不重做上游編製審計。

---

# Part 04｜04_SOURCE_MANIFEST.json（完整 JSON）

`manifest_self_hash=EXTERNAL_RECORD_ONLY`；本 JSON 是真物理檔，以下為其完整內容，供人讀核對。

```json
{
  "schema": "FHS5.PLP.PH01.W1.B0MP.SourceManifest@1",
  "pack_family": "FHS-5_PLP_PH01_W1_B0-MP",
  "revision": "r8-adopted-20261203",
  "phase": "PH01",
  "wave": "W1",
  "batch": "B0",
  "project_id": "FHS-5_PLP",
  "subject_id": "FHS-5_PLP/W1",
  "scope": "W1-NF-01",
  "profile": "GENERIC_CODEX_NATIVE_FIRST",
  "host": null,
  "adoption": {
    "state": "ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION",
    "spec_delta_A": {
      "status": "EFFECTIVE_CITED_PER_SD",
      "document": "SD §03/§05/§08.1",
      "sha256": "31ee1b0aaaf4a7d2b2d152959652dd1ffdbd00bc72019a1e60b8f08043716f03",
      "bytes": 144682,
      "per_sd": {
        "SD-01": "EFFECTIVE_CITED: PH-D02 ADOPTED_LIMITED + PH01-GENERIC-20261202-01 (S-C); live-pointer/spike/W0 fixes only",
        "SD-02": "EFFECTIVE_CITED: PH-D04 ADOPTED_LIMITED; T07/T24 original defer",
        "SD-03": "EFFECTIVE_CITED: PH-D01 ADOPTED_LIMITED; CODEX seven stages preserved",
        "SD-04": "NO_NEW_DECISION: Case Owner source selection within existing Z1/Z2/W0",
        "SD-05": "RESTATEMENT: original TPM/Reviewer/Bridge semantics; implementation fix only",
        "SD-06": "EFFECTIVE_CITED: PH-D07 ADOPTED_LIMITED; no new physical ABI delta triggered",
        "SD-07": "RESTATEMENT: original Guide nine keys/two periods/non-grant; implementation fix only",
        "SD-08": "EFFECTIVE_CITED: OWNER-AUTH-20261202-01 single-owner; D03/05/06 retained; this-round delegation in this manifest",
        "SD-09": "RESTATEMENT: original five-dimension AND/freeze/acceptance-closeout split",
        "SD-10": "RESTATEMENT: original W1M §09.5 formula and W2 READ/DRAFT",
        "SD-11": "ADOPTED_BY_B: adoption B selects this unique complete 3+2; history retained",
        "SD-12": "RESTATEMENT: GEN4 §15/ADR §7.4 timing"
      },
      "pending_future_deltas": [],
      "note": "既有有效決策直接引用；本輪不新增重大 scope/ABI/必要安全/acceptance 採納；未來新增差額須另具權，未生效者不進 live"
    },
    "contract_B": {
      "status": "ADOPTED",
      "decision_id": "B0MP-ADOPT-20261203-R8-01",
      "receipt": "ADOPTION_RECEIPT_B.json",
      "receipt_scope": "B0 document contract primary use + B0 construction start + B1 contract/first admission",
      "sha256": null,
      "note": "04 自身 exact SHA 由外置 receipt 固定；本檔只記 locator，不自 hash"
    },
    "decision_source": "User task instruction in this turn (2026-12-03) — control pack 03 START_THIN_PROMPT OWNER/AUTHORITY; materialized by CODEX under 00 §4 adoption B",
    "decision_time": "2026-12-03 Asia/Taipei",
    "scope": "PH01/W1/B0 document contract + B0 construction start + B1 contract/first admission",
    "not_granted": [
      "product effect",
      "product acceptance",
      "W1 full",
      "W3/W4",
      "Release",
      "W0/W2/G3 promotion",
      "product ABI switch",
      "protected OPS",
      "independent acceptance",
      "B1 per-op grant"
    ],
    "limits": [
      "contract primary only",
      "product canonical/ABI remains the original six files",
      "per-op product grant still required",
      "no fake independent",
      "adoption B is not product acceptance"
    ],
    "supersedes": "r7-candidate-20261203 (authoring candidate); r2-adopted-20261130 (historical adopted)"
  },
  "parent_spec": {
    "file": "FHS-5_PLP_PH01_W1M_GEN4-r2.md",
    "revision": "1.0-doc-candidate-20261130",
    "bytes": 115149,
    "raw_sha256": "c1f46c8aaa0faf9d621931b7856c300864ff1c4e7cfe6ed4fc0cd768c14d1a51",
    "adoption": "PROPOSED_NOT_ADOPTED"
  },
  "upstream": {
    "G": {
      "bytes": 164593,
      "sha256": "6e58407b8e53042c1c5ee2308f92d98c2eb0b27f76992b0c557fb6f3e34c0edd"
    },
    "A4": {
      "bytes": 361756,
      "sha256": "235e6ac23221909dec510d46f805308856912a53c4a515fee8383710cb95b3ee"
    },
    "PH": {
      "bytes": 96825,
      "sha256": "0e075721d85b53f167cc43b58666a28684b3ec81d9e1d8855142539d4b3c9735"
    },
    "W0F": {
      "bytes": 81477,
      "sha256": "086b170b0ed2f38c45884cb9fc157b8646fead97e63393a53424b01264547d9c"
    },
    "B0BP": {
      "bytes": 179922,
      "sha256": "7a35d572f3ba31f960dc507dd5ccf96dec7d2caa6f349eb7b976c23afffd5703"
    },
    "W1BP": {
      "bytes": 189537,
      "sha256": "d06375adfe951ce2f0c02a4bb7e2ec71c84da1d7b96ce640b40116b9d222538e"
    },
    "R4": {
      "bytes": 178791,
      "sha256": "66e89b8a3b7670af00feb87b8bb8138471b8d441a2b16821f641baa50c7763c4"
    },
    "SD": {
      "bytes": 144682,
      "sha256": "31ee1b0aaaf4a7d2b2d152959652dd1ffdbd00bc72019a1e60b8f08043716f03"
    },
    "BP": {
      "bytes": 164265,
      "sha256": "3f1a850d535ecde92510dec258262297cee6b27cb74001a2c0041f12f30539fd"
    }
  },
  "original_pack": {
    "Z1": {
      "root_alias": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W1_NATIVE_FIRST",
      "manifest": "05_W1_SOURCE_MANIFEST.json",
      "raw_sha256": "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc",
      "files": 6,
      "assets": 26,
      "adoption": "ADOPTED_PRIMARY_USE",
      "path_note": "原字串亂碼；以 R 實際路徑解析"
    },
    "Z2": {
      "root_alias": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W2_NATIVE_FIRST",
      "manifest": "05_W2_SOURCE_MANIFEST.json",
      "raw_sha256": "7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0",
      "files": 6,
      "assets": 25,
      "adoption": "ADOPTED_PRIMARY_USE_READ_ONLY_MATERIAL",
      "path_note": "原字串亂碼；以 R 實際路徑解析"
    }
  },
  "w0_input": {
    "state": "W0_INPUT_PARTIAL",
    "handoff": {
      "path": "G3_20261127/runs/w0_close_20261127/13/09_DELIVERY/W0_HANDOFF.md",
      "bytes": 3859,
      "sha256": "20b82d765425f9761437b14f562cc507d4d5ebb0456568d708351177d14e69c5",
      "id": "W0-NF-HANDOFF-20261125-03"
    },
    "p8": {
      "path": "G3_20261127/runs/w0_close_20261127/13/07_CONSUMER/runs/20261128T000245-5dc3792c/receipt.json",
      "sha256": "1b4bbcc96df5ecde55dcf5c8337b493fbf5fff13b09e053d83ab021dd2e2a63c",
      "checks": 863,
      "consumed": true,
      "validation_ok": true
    },
    "checklist": {
      "path": "G3_20261127/runs/w0_close_20261127/w1_out_pos/w1_checklist.json",
      "sha256": "96e66d6fd7901007cbdd8d7855a49a498a5bcf9e0fd58fb28f2c92242ab1d318",
      "items": 44
    },
    "consume": {
      "path": "G3_20261127/runs/w0_close_20261127/w1_out_pos/consume_receipt.json",
      "sha256": "cc872413ef62dde438efdc382994af83645693099d9986b53902a287e6d7166a",
      "items": 44
    },
    "evidence": {
      "sha256": "12ddc3c3f9b6805d1c9657e2e110a5ef87231bd6b78c090b1d94c6ad3fc0e26a"
    },
    "oracle": {
      "bytes": 4247,
      "sha256": "112f2902656f1122720ef275ac954e3422f896267f144f27d321fa138be382c6"
    },
    "actual_05": {
      "bytes": 28011,
      "sha256": "e3772aeed0ac1460a55b5c3659eda3d939a01ad393926b74a3d552ec7b0b97d8"
    },
    "amendment": {
      "sha256": "c9b1ca9bbcd5ce87fdbcb0fc373cb8c36d1ad8d404b55c4f7311fc6c2bbddfd5"
    },
    "candidate": "bb66a276aae8c5d6aef549832c523587fc47d247",
    "preimage": "5eab43de2d3f67d6afbb1c5f6bc390e2c391da36",
    "holds": [
      "W0MP-H01",
      "W0MP-H02",
      "W0MP-H03",
      "W0MP-H08"
    ]
  },
  "active_index": {
    "path": "00_ORSP_INDEX.md",
    "revision": "r8-adopted-20261203",
    "bytes": 53929,
    "sha256": "2e2c94cde01c004243bc626034c187a443f78179a33a2228628a0cd7f40dd703"
  },
  "recp": {
    "path": "01_RECP.md",
    "revision": "r8-adopted-20261203",
    "bytes": 35838,
    "sha256": "6a0206bbd13cc9091895d8efc439838bc4617b0b7f203ba41f8fbf88147baadf"
  },
  "ovqp_baseline": {
    "path": "02_OVQP.md",
    "section": "§1 A｜Frozen baseline",
    "revision": "r8-adopted-20261203",
    "bytes": 27556,
    "sha256": "38a90c7b42de85e2fbd8c1a2a4bec62e2a1b9ae201732a266abf6c3e7f703129",
    "state": "FROZEN_FOR_CANDIDATE"
  },
  "pack_files": [
    {
      "path": "00_ORSP_INDEX.md",
      "bytes": 53929,
      "sha256": "2e2c94cde01c004243bc626034c187a443f78179a33a2228628a0cd7f40dd703",
      "lines": 570
    },
    {
      "path": "01_RECP.md",
      "bytes": 35838,
      "sha256": "6a0206bbd13cc9091895d8efc439838bc4617b0b7f203ba41f8fbf88147baadf",
      "lines": 428
    },
    {
      "path": "02_OVQP.md",
      "bytes": 27556,
      "sha256": "38a90c7b42de85e2fbd8c1a2a4bec62e2a1b9ae201732a266abf6c3e7f703129",
      "lines": 349
    },
    {
      "path": "03_START_THIN_PROMPT.md",
      "bytes": 6172,
      "sha256": "27dbf66fab4f0e11e71ce6caef740b8212e1130451f7c8e1be391845e36211e2",
      "lines": 84
    }
  ],
  "assets": [
    {
      "path": "assets/fixtures/W1-API-01.json",
      "case_id": "W1-API-01",
      "role": "fixture",
      "bytes": 768,
      "sha256": "5d94e2ddb9cce903900b66ba55e03cf434d899eab321914c0d87ce0817bf0745",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/fixtures/W1-API-01.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W1-API-01.json",
      "case_id": "W1-API-01",
      "role": "oracle",
      "bytes": 520,
      "sha256": "0d3c5e3256dd4c6cfba30788c5c875222efa0fea50b5d1f842f09fd01ef97443",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/oracles/W1-API-01.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W1-ABI-01.json",
      "case_id": "W1-ABI-01",
      "role": "fixture",
      "bytes": 822,
      "sha256": "a0e18b8bfabc41c97d7b2ab368cbda5e6e310d35fd2713cbde4e62868b4de196",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/fixtures/W1-ABI-01.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W1-ABI-01.json",
      "case_id": "W1-ABI-01",
      "role": "oracle",
      "bytes": 565,
      "sha256": "09e608cd0fae844eac6caac5e5ed5d8f100b1ef484c9f1d21066305865867f19",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/oracles/W1-ABI-01.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W1-ABI-02.json",
      "case_id": "W1-ABI-02",
      "role": "fixture",
      "bytes": 800,
      "sha256": "9a62f6d1912f1ebf707202882c47916f4e9bcae1420a820fa031358a022f9ae6",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/fixtures/W1-ABI-02.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W1-ABI-02.json",
      "case_id": "W1-ABI-02",
      "role": "oracle",
      "bytes": 549,
      "sha256": "ea236a6629f8f12222f5d90140a9d2362488b8449da998b4f1d6f1ed6ec90c2f",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/oracles/W1-ABI-02.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W1-R3-03.json",
      "case_id": "W1-R3-03",
      "role": "fixture",
      "bytes": 879,
      "sha256": "066909b9f3228bca6064a0e4437e3e06183b2e63806ab6653a2323038e0a42ba",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/fixtures/W1-R3-03.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W1-R3-03.json",
      "case_id": "W1-R3-03",
      "role": "oracle",
      "bytes": 557,
      "sha256": "ce7e1e2092f85091bf9e95337092de7af4b1df8e1e81e1718815007df5ed6caa",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/oracles/W1-R3-03.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W1-R3-05.json",
      "case_id": "W1-R3-05",
      "role": "fixture",
      "bytes": 769,
      "sha256": "59552d7790f88b818f79883d42a5894dfc8a295b80957c5d2eff06ce3f592da2",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/fixtures/W1-R3-05.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W1-R3-05.json",
      "case_id": "W1-R3-05",
      "role": "oracle",
      "bytes": 557,
      "sha256": "1c6ccd0a53d14f40058fef76ee51d89762c00290280333e3b452c37d43f10b45",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/oracles/W1-R3-05.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W1-R3-01.json",
      "case_id": "W1-R3-01",
      "role": "fixture",
      "bytes": 796,
      "sha256": "c786785e330bf09060b60fe9e8767f637345331f51ab512f1e00a59d210d54bf",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/fixtures/W1-R3-01.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W1-R3-01.json",
      "case_id": "W1-R3-01",
      "role": "oracle",
      "bytes": 519,
      "sha256": "6f256ac33dafe2a7c21d7cb5a39c099578ba60427d03d280c6923277877d4be3",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/oracles/W1-R3-01.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W1-HOST-02.json",
      "case_id": "W1-HOST-02",
      "role": "fixture",
      "bytes": 786,
      "sha256": "9159143898ac741d8726390d60e776d3065ab40e7cfd3d48027d861c6f5ccea9",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/fixtures/W1-HOST-02.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W1-HOST-02.json",
      "case_id": "W1-HOST-02",
      "role": "oracle",
      "bytes": 551,
      "sha256": "0af129228279a3b0fa80bd00a696175c6aa649ac7ad2e5f239b434ae0ffaa9fe",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/oracles/W1-HOST-02.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W1-HOST-03.json",
      "case_id": "W1-HOST-03",
      "role": "fixture",
      "bytes": 739,
      "sha256": "1d7de26b5528bf6819d9647d52cc54e6c40c1b9adafb752f216422e6d41cc1a6",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/fixtures/W1-HOST-03.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W1-HOST-03.json",
      "case_id": "W1-HOST-03",
      "role": "oracle",
      "bytes": 545,
      "sha256": "f91f4fbb09a9c66c2f6f6aee9848f9774bc98d3a1c9195c48c6d95aabb55cf6f",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/oracles/W1-HOST-03.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W1-SEC-01.json",
      "case_id": "W1-SEC-01",
      "role": "fixture",
      "bytes": 774,
      "sha256": "3a0c56efde4454937375624e485e92f975f68e4862d10b9de4bc8e7c5ab0fc67",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/fixtures/W1-SEC-01.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W1-SEC-01.json",
      "case_id": "W1-SEC-01",
      "role": "oracle",
      "bytes": 568,
      "sha256": "284675cc464e870b419ffe5e5cec54a9a252cffcf5238b32c020d5b5b45fc82d",
      "source_namespace": "FHS5-PLP/PH01/W1/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/assets/oracles/W1-SEC-01.json",
      "advice": "EXACT_ORIGINAL_COPY",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W2-AUTH-01.json",
      "case_id": "W2-AUTH-01",
      "role": "fixture",
      "bytes": 893,
      "sha256": "80502748eece6d9619adb03228740f04f60dfe3fc918b22f75d19520d99045fa",
      "source_namespace": "FHS5-PLP/PH01/W2/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/assets/fixtures/W2-AUTH-01.json",
      "advice": "EXACT_ORIGINAL_COPY_READ_ONLY_MATERIAL",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W2-AUTH-01.json",
      "case_id": "W2-AUTH-01",
      "role": "oracle",
      "bytes": 880,
      "sha256": "6365e89546a7cd9755d78e03d27589c16e6a1bb4d17ee6b47a7008207e644b5f",
      "source_namespace": "FHS5-PLP/PH01/W2/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/assets/oracles/W2-AUTH-01.json",
      "advice": "EXACT_ORIGINAL_COPY_READ_ONLY_MATERIAL",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/fixtures/W2-DELTA-01.json",
      "case_id": "W2-DELTA-01",
      "role": "fixture",
      "bytes": 3521,
      "sha256": "cb61b06f00559edcfa4d8fbc43c6fa812d4aa3cb1e19c65b1d5dac1bfe5e07ca",
      "source_namespace": "FHS5-PLP/PH01/W2/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/assets/fixtures/W2-DELTA-01.json",
      "advice": "EXACT_ORIGINAL_COPY_READ_ONLY_MATERIAL",
      "copied": true,
      "verified": true
    },
    {
      "path": "assets/oracles/W2-DELTA-01.json",
      "case_id": "W2-DELTA-01",
      "role": "oracle",
      "bytes": 1221,
      "sha256": "155dc1054bcc6a79d7c981a48abd4778618fa314ecfbbb443815ee15dcd293b5",
      "source_namespace": "FHS5-PLP/PH01/W2/B0-MP",
      "source_member": "01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/assets/oracles/W2-DELTA-01.json",
      "advice": "EXACT_ORIGINAL_COPY_READ_ONLY_MATERIAL",
      "copied": true,
      "verified": true
    }
  ],
  "source_refs": [
    {
      "source_id": "G",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\FHS-5_GEN4_重構方案_r2.md",
      "bytes": 164593,
      "sha256": "6e58407b8e53042c1c5ee2308f92d98c2eb0b27f76992b0c557fb6f3e34c0edd",
      "role": "上位 GEN4 重構方案",
      "adoption": "UPSTREAM",
      "original_path_text": "FHS-5_GEN4_重構方案_r2.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\FHS-5_GEN4_重構方案_r2.md",
        "observed_bytes": 164593,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "A4",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\FHS-5_PLP_PROG_全PROJ_GEN4重構_ADR.md",
      "bytes": 361756,
      "sha256": "235e6ac23221909dec510d46f805308856912a53c4a515fee8383710cb95b3ee",
      "role": "ADR §9.4 B0 編製合同",
      "adoption": "UPSTREAM",
      "original_path_text": "FHS-5_PLP_PROG_全PROJ_GEN4重構_ADR.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\FHS-5_PLP_PROG_全PROJ_GEN4重構_ADR.md",
        "observed_bytes": 361756,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "PH",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PH01-02\\FHS-5_PLP_PH01\\FHS-5_PLP_PH01.md",
      "bytes": 96825,
      "sha256": "0e075721d85b53f167cc43b58666a28684b3ec81d9e1d8855142539d4b3c9735",
      "role": "PH01 §05.8/§08/§11.5.3",
      "adoption": "UPSTREAM",
      "original_path_text": "FHS-5_PLP_PH01.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PH01-02\\FHS-5_PLP_PH01\\FHS-5_PLP_PH01.md",
        "observed_bytes": 96825,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "W0F",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP\\FHS-5_PLP_PH01_W0-MP\\FHS-5_PLP_PH01_W0-MP_完整實質正文.md",
      "bytes": 81477,
      "sha256": "086b170b0ed2f38c45884cb9fc157b8646fead97e63393a53424b01264547d9c",
      "role": "W0-MP 04 A–F / 02 / 03 / 10",
      "adoption": "SCOPED_CANDIDATE",
      "original_path_text": "FHS-5_PLP_PH01_W0-MP_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PH01_W0-W4_MP\\FHS-5_PLP_PH01_W0-MP\\FHS-5_PLP_PH01_W0-MP_完整實質正文.md",
        "observed_bytes": 81477,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "W1F",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_WM\\FHS-5_PLP_PH01_W1M_GEN4-r2.md",
      "bytes": 115149,
      "sha256": "c1f46c8aaa0faf9d621931b7856c300864ff1c4e7cfe6ed4fc0cd768c14d1a51",
      "role": "W1M GEN4-r2 §03–§12",
      "adoption": "PROPOSED_NOT_ADOPTED",
      "original_path_text": "FHS-5_PLP_PH01_W1M_GEN4-r2.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_WM\\FHS-5_PLP_PH01_W1M_GEN4-r2.md",
        "observed_bytes": 115149,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "W1BP",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_WM\\OLD\\FHS-5_PLP_PH01_W1M_藍圖.md",
      "bytes": 189537,
      "sha256": "d06375adfe951ce2f0c02a4bb7e2ec71c84da1d7b96ce640b40116b9d222538e",
      "role": "W1M 原義歷史 mapping",
      "adoption": "DESIGN_REFERENCE",
      "original_path_text": "FHS-5_PLP_PH01_W1M_藍圖.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_WM\\OLD\\FHS-5_PLP_PH01_W1M_藍圖.md",
        "observed_bytes": 189537,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "B0BP",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP\\OLD\\FHS-5_PLP_PH01_W1_B0-MP_藍圖.md",
      "bytes": 179922,
      "sha256": "7a35d572f3ba31f960dc507dd5ccf96dec7d2caa6f349eb7b976c23afffd5703",
      "role": "B0 編製合同",
      "adoption": "DESIGN_CANDIDATE",
      "original_path_text": "FHS-5_PLP_PH01_W1_B0-MP_藍圖.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PH01_W0-W4_MP\\OLD\\FHS-5_PLP_PH01_W1_B0-MP_藍圖.md",
        "observed_bytes": 179922,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "D",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\OLD\\FHS-5_GEN4_討論r2.md",
      "bytes": 416256,
      "sha256": "10ac6931f2ee3e9e0b0145fabf06d80b194f1664f432702c9457aa70eec48d78",
      "role": "使用者原意／承載分工",
      "adoption": "METHOD",
      "original_path_text": "FHS-5_GEN4_討論r2.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\OLD\\FHS-5_GEN4_討論r2.md",
        "observed_bytes": 416256,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "O",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\OAEA_藍圖_v3.0_r2.md",
      "bytes": 865447,
      "sha256": "0dfc1db96755273424667a2462c0424dbe5b1391e89cb005cb3d0cdfcac83ef1",
      "role": "§3.6–3.8 最小控制",
      "adoption": "METHOD",
      "original_path_text": "OAEA_藍圖_v3.0_r2.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\OAEA_藍圖_v3.0_r2.md",
        "observed_bytes": 865447,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "P",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\FHS-5_W0_當期未閉合項目定向解阻_成熟技術復用_待升級取捨暨結案工程_方案.md",
      "bytes": 47479,
      "sha256": "326f74b5b8aa38e722433b88da2f8aaef9da8310e80d93ca57725fd5c047bd8c",
      "role": "§09–12 復用／待升級",
      "adoption": "METHOD",
      "original_path_text": "FHS-5_W0_當期未閉合項目定向解阻_成熟技術復用_待升級取捨暨結案工程_方案.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_Native-first_重構\\FHS-5_GEN4\\FHS-5_W0_當期未閉合項目定向解阻_成熟技術復用_待升級取捨暨結案工程_方案.md",
        "observed_bytes": 47479,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "K",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP\\OLD\\FHS-5_W0_本地CODEX_最小執行控制包.md",
      "bytes": 20031,
      "sha256": "e4d800dcfb6a77a1cc0c9ec9c3c69c9ce91b84c0b0eca79fb0ba9880e4e3c507",
      "role": "§3/7–10 最小施工",
      "adoption": "METHOD",
      "original_path_text": "FHS-5_W0_本地CODEX_最小執行控制包.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PH01_W0-W4_MP\\OLD\\FHS-5_W0_本地CODEX_最小執行控制包.md",
        "observed_bytes": 20031,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "H",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP\\ALL WAVE_CLOSEOUT & HANDOFF\\FHS-5_W0_結案_任務交接報告.md",
      "bytes": 94641,
      "sha256": "67d2b44d4d32247c1ac980d65a6425e81165792ee88e8c51f105e2366ebc3571",
      "role": "§5/7/8/10 CR／G17",
      "adoption": "HISTORICAL",
      "original_path_text": "FHS-5_W0_結案_任務交接報告.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PH01_W0-W4_MP\\ALL WAVE_CLOSEOUT & HANDOFF\\FHS-5_W0_結案_任務交接報告.md",
        "observed_bytes": 94641,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "E",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP\\ALL WAVE_CLOSEOUT & HANDOFF\\FHS-5_W0_結案_執行紀錄.md",
      "bytes": 569611,
      "sha256": "ac2e2278a23cb98177dd1f97465170116f175e64698fc6792afe70c4eb001ae9",
      "role": "歷史執行紀錄（未逐 raw 讀）",
      "adoption": "HISTORICAL",
      "original_path_text": "FHS-5_W0_結案_執行紀錄.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PH01_W0-W4_MP\\ALL WAVE_CLOSEOUT & HANDOFF\\FHS-5_W0_結案_執行紀錄.md",
        "observed_bytes": 569611,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "M0",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_Native-first_重構\\FHS5_第三代重構\\FHS-5_PLP_W0M_第三代Native-first_完整實質正文.md",
      "bytes": 48986,
      "sha256": "3040d6a2b0b7f563c65434e5cddba33ab3118d93cbfdcdb25e741b3896b6e8db",
      "role": "W0 基線",
      "adoption": "HISTORICAL",
      "original_path_text": "FHS-5_PLP_W0M_第三代Native-first_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_Native-first_重構\\FHS5_第三代重構\\FHS-5_PLP_W0M_第三代Native-first_完整實質正文.md",
        "observed_bytes": 48986,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "M1",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_Native-first_重構\\FHS5_第三代重構\\FHS-5_PLP_W1M_第三代Native-first_完整實質正文.md",
      "bytes": 48012,
      "sha256": "a0d008054de83c865103c8f62e41a6cbc5fe6a8f871c8dfae74b37b13c633c00",
      "role": "W1 原 13 章",
      "adoption": "HISTORICAL",
      "original_path_text": "FHS-5_PLP_W1M_第三代Native-first_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_Native-first_重構\\FHS5_第三代重構\\FHS-5_PLP_W1M_第三代Native-first_完整實質正文.md",
        "observed_bytes": 48012,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "M2",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_Native-first_重構\\FHS5_第三代重構\\FHS-5_PLP_W2M_第三代Native-first_完整實質正文.md",
      "bytes": 42426,
      "sha256": "faf471a50c941bd10848f80b10397add61b6ebe982ce5185c307471b666ed0ea",
      "role": "W2 minimal predecessor",
      "adoption": "HISTORICAL",
      "original_path_text": "FHS-5_PLP_W2M_第三代Native-first_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_Native-first_重構\\FHS5_第三代重構\\FHS-5_PLP_W2M_第三代Native-first_完整實質正文.md",
        "observed_bytes": 42426,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "N00",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROG-00_CODEX-NATIVE-FIRST_完整實質正文.md",
      "bytes": 126626,
      "sha256": "cdd1d76ec20fad19bff96153b11a65a1d0ba98074e4d68d2abfaae5a72c89797",
      "role": "原 PI",
      "adoption": "UPSTREAM_PI",
      "original_path_text": "FHS-5_PLP_PROG-00_CODEX-NATIVE-FIRST_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROG-00_CODEX-NATIVE-FIRST_完整實質正文.md",
        "observed_bytes": 126626,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "N01",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-01_CODEX-NATIVE-FIRST_完整實質正文.md",
      "bytes": 68023,
      "sha256": "aa823374dabce5218611a248fda3c8f68a7f0b0d6b51ffa2e4915f7aec4d0392",
      "role": "原 PI",
      "adoption": "UPSTREAM_PI",
      "original_path_text": "FHS-5_PLP_PROJ-01_CODEX-NATIVE-FIRST_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-01_CODEX-NATIVE-FIRST_完整實質正文.md",
        "observed_bytes": 68023,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "N02",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-02_CODEX-NATIVE-FIRST_完整實質正文.md",
      "bytes": 65006,
      "sha256": "37022f33e5a67ad3165b0a47d36b359255f13719047fa71508e2b80624fc3884",
      "role": "原 PI",
      "adoption": "UPSTREAM_PI",
      "original_path_text": "FHS-5_PLP_PROJ-02_CODEX-NATIVE-FIRST_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-02_CODEX-NATIVE-FIRST_完整實質正文.md",
        "observed_bytes": 65006,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "N03",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-03_CODEX-NATIVE-FIRST_完整實質正文.md",
      "bytes": 56268,
      "sha256": "a13a9df4252a557a3e246035f136295fe1cad5990e828f9ec3d5df083307db98",
      "role": "原 PI",
      "adoption": "UPSTREAM_PI",
      "original_path_text": "FHS-5_PLP_PROJ-03_CODEX-NATIVE-FIRST_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-03_CODEX-NATIVE-FIRST_完整實質正文.md",
        "observed_bytes": 56268,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "N04",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-04_CODEX-NATIVE-FIRST_完整實質正文.md",
      "bytes": 57182,
      "sha256": "fb529a784b7d929f15a23ed63ea82b7d5f5117e927311b1f164eb005da469323",
      "role": "原 PI",
      "adoption": "UPSTREAM_PI",
      "original_path_text": "FHS-5_PLP_PROJ-04_CODEX-NATIVE-FIRST_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-04_CODEX-NATIVE-FIRST_完整實質正文.md",
        "observed_bytes": 57182,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "N05",
      "label": "DL",
      "root": "S",
      "path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-05_CODEX-NATIVE-FIRST_完整實質正文.md",
      "bytes": 67845,
      "sha256": "794d91cc8080715886d5dc30b92e74b1f123fbe0aee47256bf1e84d749648dfe",
      "role": "原 PI",
      "adoption": "UPSTREAM_PI",
      "original_path_text": "FHS-5_PLP_PROJ-05_CODEX-NATIVE-FIRST_完整實質正文.md",
      "path_repair": "REPAIRED_UNDER_S_BY_SHA256",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PROG_全PROJ\\FHS-5_PLP_PROJ-05_CODEX-NATIVE-FIRST_完整實質正文.md",
        "observed_bytes": 67845,
        "method": "sha256-scan-under-S"
      }
    },
    {
      "source_id": "Z1/00_W1_PI_PD.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/00_W1_PI_PD.md",
      "bytes": 43853,
      "sha256": "9c675eaad7b147b4cf854fc97e2c79d387418b87068f34f4185f2b130a46780d",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 43853,
        "observed_sha256": "9c675eaad7b147b4cf854fc97e2c79d387418b87068f34f4185f2b130a46780d"
      }
    },
    {
      "source_id": "Z1/01_W1_DEV_ECP.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/01_W1_DEV_ECP.md",
      "bytes": 25875,
      "sha256": "6e1652cd14a0b5a278690ed45d50ec7c9b8b5a80b0629e4b65af27828ba2664a",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 25875,
        "observed_sha256": "6e1652cd14a0b5a278690ed45d50ec7c9b8b5a80b0629e4b65af27828ba2664a"
      }
    },
    {
      "source_id": "Z1/02_W1_OPS_ECP.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/02_W1_OPS_ECP.md",
      "bytes": 16267,
      "sha256": "7bb35da7276de8e552fd8f7a315cd704495b77eb1401f8ddde65452658255ecd",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 16267,
        "observed_sha256": "7bb35da7276de8e552fd8f7a315cd704495b77eb1401f8ddde65452658255ecd"
      }
    },
    {
      "source_id": "Z1/03_W1_TQAEP.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/03_W1_TQAEP.md",
      "bytes": 25102,
      "sha256": "9058d7a2c7e1bf00734c3b15526ceff052390b7747bfbb132018cc9fa0b112e2",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 25102,
        "observed_sha256": "9058d7a2c7e1bf00734c3b15526ceff052390b7747bfbb132018cc9fa0b112e2"
      }
    },
    {
      "source_id": "Z1/04_W1_START_THIN_PROMPT.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/04_W1_START_THIN_PROMPT.md",
      "bytes": 2030,
      "sha256": "93c17ddf1ee8a8131ecebcfcac40e51fb4c5753732ed065e1adba94ee05ba7ad",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 2030,
        "observed_sha256": "93c17ddf1ee8a8131ecebcfcac40e51fb4c5753732ed065e1adba94ee05ba7ad"
      }
    },
    {
      "source_id": "Z1/05_W1_SOURCE_MANIFEST.json",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W1_NATIVE_FIRST/05_W1_SOURCE_MANIFEST.json",
      "bytes": 19648,
      "sha256": "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 19648,
        "observed_sha256": "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc"
      }
    },
    {
      "source_id": "Z2/00_W2_PI_PD.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/00_W2_PI_PD.md",
      "bytes": 70727,
      "sha256": "a8e0eaea311a2b6d9723b6ee68e6533d11f59b274563c2313cf04a3f01a75902",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 70727,
        "observed_sha256": "a8e0eaea311a2b6d9723b6ee68e6533d11f59b274563c2313cf04a3f01a75902"
      }
    },
    {
      "source_id": "Z2/01_W2_DEV_ECP.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/01_W2_DEV_ECP.md",
      "bytes": 27600,
      "sha256": "90f6cfc2b20046d1a793112b2f0f8c8d2e5e6eb5f6f013434b5b4e0d6e2641a7",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 27600,
        "observed_sha256": "90f6cfc2b20046d1a793112b2f0f8c8d2e5e6eb5f6f013434b5b4e0d6e2641a7"
      }
    },
    {
      "source_id": "Z2/02_W2_OPS_ECP.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/02_W2_OPS_ECP.md",
      "bytes": 24678,
      "sha256": "f4e5424c6d40e8af832df44d9e5190fefe5ec2a7fc73ba904c59b026f8e2c745",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 24678,
        "observed_sha256": "f4e5424c6d40e8af832df44d9e5190fefe5ec2a7fc73ba904c59b026f8e2c745"
      }
    },
    {
      "source_id": "Z2/03_W2_TQAEP.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/03_W2_TQAEP.md",
      "bytes": 28297,
      "sha256": "f45475d0069d076142310a637c5cba792e489e26300f924c0e63c3cd319e4a18",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 28297,
        "observed_sha256": "f45475d0069d076142310a637c5cba792e489e26300f924c0e63c3cd319e4a18"
      }
    },
    {
      "source_id": "Z2/04_W2_START_THIN_PROMPT.md",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/04_W2_START_THIN_PROMPT.md",
      "bytes": 2255,
      "sha256": "9f473398f8e1695ee76d9270c14613ffd49e253de74f590268966ebc9a313e8e",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 2255,
        "observed_sha256": "9f473398f8e1695ee76d9270c14613ffd49e253de74f590268966ebc9a313e8e"
      }
    },
    {
      "source_id": "Z2/05_W2_SOURCE_MANIFEST.json",
      "label": "R",
      "root": "R",
      "path": "FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL/01_BODY/FHS-5_PLP_W2_NATIVE_FIRST/05_W2_SOURCE_MANIFEST.json",
      "bytes": 19147,
      "sha256": "7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0",
      "role": "原採納六檔",
      "adoption": "ADOPTED_PRIMARY_USE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 19147,
        "observed_sha256": "7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0"
      }
    },
    {
      "source_id": "W/W1/impl/w1_consumer.py",
      "label": "W",
      "root": "W",
      "path": "PH02_HISTORICAL/FHS_B0_B1/W1/impl/w1_consumer.py",
      "bytes": 6602,
      "sha256": "b380fbbb1d780892e8ecdeb855c607b5bc8392705b0f0c7ceffe9f10e57cb7d5",
      "role": "C1/C8 consumer",
      "adoption": "SOURCE_BOUND_SIGNATURE_ONLY",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "PH02_HISTORICAL\\FHS_B0_B1\\W1\\impl\\w1_consumer.py",
        "observed_bytes": 6602,
        "observed_sha256": "b380fbbb1d780892e8ecdeb855c607b5bc8392705b0f0c7ceffe9f10e57cb7d5",
        "locator_kind": "HISTORICAL_PREFIX"
      },
      "path_repair": "ADDED_HISTORICAL_PREFIX; PIN_UNCHANGED"
    },
    {
      "source_id": "W/W1/impl/tpm_contracts_nf.py",
      "label": "W",
      "root": "W",
      "path": "PH02_HISTORICAL/FHS_B0_B1/W1/impl/tpm_contracts_nf.py",
      "bytes": 24532,
      "sha256": "4c08de5e5a90e3208ac61cc2493e5db2e0f3999daa8e7d31b016f853a2e0e209",
      "role": "C2 TPM/Reviewer",
      "adoption": "SOURCE_BOUND_SIGNATURE_ONLY",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "PH02_HISTORICAL\\FHS_B0_B1\\W1\\impl\\tpm_contracts_nf.py",
        "observed_bytes": 24532,
        "observed_sha256": "4c08de5e5a90e3208ac61cc2493e5db2e0f3999daa8e7d31b016f853a2e0e209",
        "locator_kind": "HISTORICAL_PREFIX"
      },
      "path_repair": "ADDED_HISTORICAL_PREFIX; PIN_UNCHANGED"
    },
    {
      "source_id": "W/W1/impl/bridge_nf.py",
      "label": "W",
      "root": "W",
      "path": "PH02_HISTORICAL/FHS_B0_B1/W1/impl/bridge_nf.py",
      "bytes": 17946,
      "sha256": "b671eacf08ad7ab423874e7c799ea84188b26e53968c59e4b86f2bc38d8f78db",
      "role": "C3 Bridge 四 API",
      "adoption": "SOURCE_BOUND_SIGNATURE_ONLY",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "PH02_HISTORICAL\\FHS_B0_B1\\W1\\impl\\bridge_nf.py",
        "observed_bytes": 17946,
        "observed_sha256": "b671eacf08ad7ab423874e7c799ea84188b26e53968c59e4b86f2bc38d8f78db",
        "locator_kind": "HISTORICAL_PREFIX"
      },
      "path_repair": "ADDED_HISTORICAL_PREFIX; PIN_UNCHANGED"
    },
    {
      "source_id": "W/W1/impl/guide_nf.py",
      "label": "W",
      "root": "W",
      "path": "PH02_HISTORICAL/FHS_B0_B1/W1/impl/guide_nf.py",
      "bytes": 13516,
      "sha256": "90e9b6b5fbd596ca85150ddb2bb721f4cdc1c1cc49ce0f34d5617040096c928e",
      "role": "C4 Guide",
      "adoption": "SOURCE_BOUND_SIGNATURE_ONLY",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "PH02_HISTORICAL\\FHS_B0_B1\\W1\\impl\\guide_nf.py",
        "observed_bytes": 13516,
        "observed_sha256": "90e9b6b5fbd596ca85150ddb2bb721f4cdc1c1cc49ce0f34d5617040096c928e",
        "locator_kind": "HISTORICAL_PREFIX"
      },
      "path_repair": "ADDED_HISTORICAL_PREFIX; PIN_UNCHANGED"
    },
    {
      "source_id": "W/W1/impl/body_resolver.py",
      "label": "W",
      "root": "W",
      "path": "PH02_HISTORICAL/FHS_B0_B1/W1/impl/body_resolver.py",
      "bytes": 11776,
      "sha256": "d1ee5c7e1b299a0bdc7fa22842872ab5682d6ec786c1ccd1ec06d62293bba857",
      "role": "C3/C7 BodyResolver",
      "adoption": "SOURCE_BOUND_SIGNATURE_ONLY",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "PH02_HISTORICAL\\FHS_B0_B1\\W1\\impl\\body_resolver.py",
        "observed_bytes": 11776,
        "observed_sha256": "d1ee5c7e1b299a0bdc7fa22842872ab5682d6ec786c1ccd1ec06d62293bba857",
        "locator_kind": "HISTORICAL_PREFIX"
      },
      "path_repair": "ADDED_HISTORICAL_PREFIX; PIN_UNCHANGED"
    },
    {
      "source_id": "W/W1/impl/nf_reader.py",
      "label": "W",
      "root": "W",
      "path": "PH02_HISTORICAL/FHS_B0_B1/W1/impl/nf_reader.py",
      "bytes": 24751,
      "sha256": "1f7649438b5ea776c5058bb69fb6c66816763fbd693706b3dc6a4556ee092020",
      "role": "C5 legacy reader",
      "adoption": "SOURCE_BOUND_SIGNATURE_ONLY",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "PH02_HISTORICAL\\FHS_B0_B1\\W1\\impl\\nf_reader.py",
        "observed_bytes": 24751,
        "observed_sha256": "1f7649438b5ea776c5058bb69fb6c66816763fbd693706b3dc6a4556ee092020",
        "locator_kind": "HISTORICAL_PREFIX"
      },
      "path_repair": "ADDED_HISTORICAL_PREFIX; PIN_UNCHANGED"
    },
    {
      "source_id": "W/W1/check/w2_receiver.py",
      "label": "W",
      "root": "W",
      "path": "PH02_HISTORICAL/FHS_B0_B1/W1/check/w2_receiver.py",
      "bytes": 43052,
      "sha256": "28bc674b564102b44bfa196ed0d2ce8d78f88018e8670b1d7c02bf0640244595",
      "role": "C8 W2 receiver",
      "adoption": "SOURCE_BOUND_SIGNATURE_ONLY",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "PH02_HISTORICAL\\FHS_B0_B1\\W1\\check\\w2_receiver.py",
        "observed_bytes": 43052,
        "observed_sha256": "28bc674b564102b44bfa196ed0d2ce8d78f88018e8670b1d7c02bf0640244595",
        "locator_kind": "HISTORICAL_PREFIX"
      },
      "path_repair": "ADDED_HISTORICAL_PREFIX; PIN_UNCHANGED"
    },
    {
      "source_id": "W/W1/impl/w2_inbound.py",
      "label": "W",
      "root": "W",
      "path": "PH02_HISTORICAL/FHS_B0_B1/W1/impl/w2_inbound.py",
      "bytes": 11374,
      "sha256": "391dd7072ca84ab3ef40a859867efc2cdcfd3be186ab9e6892e44d145aab0555",
      "role": "C8 W2 inbound",
      "adoption": "SOURCE_BOUND_SIGNATURE_ONLY",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "PH02_HISTORICAL\\FHS_B0_B1\\W1\\impl\\w2_inbound.py",
        "observed_bytes": 11374,
        "observed_sha256": "391dd7072ca84ab3ef40a859867efc2cdcfd3be186ab9e6892e44d145aab0555",
        "locator_kind": "HISTORICAL_PREFIX"
      },
      "path_repair": "ADDED_HISTORICAL_PREFIX; PIN_UNCHANGED"
    },
    {
      "source_id": "W/G3_20261127/lib/g3pack.py",
      "label": "W",
      "root": "W",
      "path": "PH02_HISTORICAL/FHS_B0_B1/G3_20261127/lib/g3pack.py",
      "bytes": 10437,
      "sha256": "f3bd4621a2fd21cba18b69c964984f4e0f9c84ee4262d13146e6faa516ae17b4",
      "role": "C1/C5 selector",
      "adoption": "SOURCE_BOUND_SIGNATURE_ONLY",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "PH02_HISTORICAL\\FHS_B0_B1\\G3_20261127\\lib\\g3pack.py",
        "observed_bytes": 10437,
        "observed_sha256": "f3bd4621a2fd21cba18b69c964984f4e0f9c84ee4262d13146e6faa516ae17b4",
        "locator_kind": "HISTORICAL_PREFIX"
      },
      "path_repair": "ADDED_HISTORICAL_PREFIX; PIN_UNCHANGED"
    },
    {
      "source_id": "R4",
      "label": "S",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP/FHS-5_W1_B0-MP_完整收斂結案與B1准入_工程方案_r4.md",
      "bytes": 178791,
      "sha256": "66e89b8a3b7670af00feb87b8bb8138471b8d441a2b16821f641baa50c7763c4",
      "role": "DIRECTED_UNBLOCK_AND_CONVERGENCE",
      "adoption": "AUTHORING_INPUT",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 178791,
        "observed_sha256": "66e89b8a3b7670af00feb87b8bb8138471b8d441a2b16821f641baa50c7763c4"
      }
    },
    {
      "source_id": "SD",
      "label": "S",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP/FHS-5_PLP_PH01_W1_B0-MP_必要規格差額核證及具權採納.md",
      "bytes": 144682,
      "sha256": "31ee1b0aaaf4a7d2b2d152959652dd1ffdbd00bc72019a1e60b8f08043716f03",
      "role": "SPEC_DELTA_CANDIDATE",
      "adoption": "PENDING_OWNER_ADOPTION",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 144682,
        "observed_sha256": "31ee1b0aaaf4a7d2b2d152959652dd1ffdbd00bc72019a1e60b8f08043716f03"
      }
    },
    {
      "source_id": "BP",
      "label": "S",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP/FHS-5_PLP_PH01_W1_B0-MP_升級藍圖.md",
      "bytes": 164265,
      "sha256": "3f1a850d535ecde92510dec258262297cee6b27cb74001a2c0041f12f30539fd",
      "role": "AUTHORING_BLUEPRINT",
      "adoption": "AUTHORING_INPUT",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 164265,
        "observed_sha256": "3f1a850d535ecde92510dec258262297cee6b27cb74001a2c0041f12f30539fd"
      }
    },
    {
      "source_id": "EXEC-1",
      "label": "S",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP/ALL WAVE_CLOSEOUT & HANDOFF/FHS-5_PLP_PH01_W1_B0-MP_執行紀錄-1.md",
      "bytes": 1364578,
      "sha256": "f628e1ac4f3d9fc42f6629c480626f2be513327a21eef18d906289a59535dee2",
      "role": "FIRST_INDEPENDENT_EXECUTION_RECORD",
      "adoption": "HISTORICAL_EVIDENCE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 1364578,
        "observed_sha256": "f628e1ac4f3d9fc42f6629c480626f2be513327a21eef18d906289a59535dee2"
      }
    },
    {
      "source_id": "EXEC-2",
      "label": "S",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP/ALL WAVE_CLOSEOUT & HANDOFF/FHS-5_PLP_PH01_W1_B0-MP_執行紀錄-2.md",
      "bytes": 384318,
      "sha256": "2e5d8b74110b2310f97fe7658c5b4033be93e466df53a5b653849b71b8c4170e",
      "role": "EXECUTION_RECORD",
      "adoption": "HISTORICAL_EVIDENCE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 384318,
        "observed_sha256": "2e5d8b74110b2310f97fe7658c5b4033be93e466df53a5b653849b71b8c4170e"
      }
    },
    {
      "source_id": "HANDOFF-1",
      "label": "S",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP/ALL WAVE_CLOSEOUT & HANDOFF/FHS-5_PLP_PH01_W1_B0-MP_任務交接報告.md",
      "bytes": 131216,
      "sha256": "dbcf7fc8fadedccb0905bba99efb4d557339057cf0e065f63217878074376f65",
      "role": "HANDOFF_REPORT",
      "adoption": "HISTORICAL_EVIDENCE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 131216,
        "observed_sha256": "dbcf7fc8fadedccb0905bba99efb4d557339057cf0e065f63217878074376f65"
      }
    },
    {
      "source_id": "HANDOFF-2",
      "label": "S",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP/ALL WAVE_CLOSEOUT & HANDOFF/FHS-5_PLP_PH01_W1_B0-MP_任務交接報告-2.md",
      "bytes": 108565,
      "sha256": "6fd8a43197a7729a71ac727a055372620eaad0662697e52af8475b85e5a06844",
      "role": "HANDOFF_REPORT",
      "adoption": "HISTORICAL_EVIDENCE",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 108565,
        "observed_sha256": "6fd8a43197a7729a71ac727a055372620eaad0662697e52af8475b85e5a06844"
      }
    },
    {
      "source_id": "DMP-R02",
      "label": "S",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP/OLD/FHS-5_PLP_PH01_W1_B0-DMP-r02.md",
      "bytes": 32155,
      "sha256": "15817c89151c83ea9519f6f53d729f2d78dcc4edaf228698472c3f32c771701d",
      "role": "ADOPTED_BOUNDED_DELTA",
      "adoption": "HISTORICAL_ADOPTED",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_bytes": 32155,
        "observed_sha256": "15817c89151c83ea9519f6f53d729f2d78dcc4edaf228698472c3f32c771701d"
      }
    },
    {
      "source_id": "R4-DISCUSS",
      "label": "S",
      "root": "S",
      "path": "FHS-5_PLP_PH01_W0-W4_MP/OLD/FHS-5_W1_B0-MP_工程方案_r4_升級討論.md",
      "bytes": 93839,
      "sha256": "7d08a97a6f46543f023f9f6b0c8535acacb95271583c11a8ebfa6b34a4538436",
      "role": "DESIGN_DISCUSSION",
      "adoption": "AUTHORING_INPUT",
      "recheck": {
        "status": "MATCH_PIN",
        "observed_path": "FHS-5_PLP_PH01_W0-W4_MP/OLD/FHS-5_W1_B0-MP_工程方案_r4_升級討論.md",
        "observed_bytes": 93839,
        "observed_sha256": "7d08a97a6f46543f023f9f6b0c8535acacb95271583c11a8ebfa6b34a4538436",
        "method": "sha256-scan-under-S",
        "note": "locator repaired in r8 (missing OLD/)"
      }
    }
  ],
  "work_order_refs": [
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-O1",
      "case_id": "W1-HOST-01"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-O1",
      "case_id": "W1-HOST-02"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-O1",
      "case_id": "W1-HOST-03"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-D4",
      "case_id": "W1-HERMES-01"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-D2",
      "case_id": "W1-ABI-01"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-D2",
      "case_id": "W1-ABI-02"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-D1",
      "case_id": "W1-SEC-01"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-D2",
      "case_id": "W1-API-01"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-O3",
      "case_id": "W1-R3-01"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-O3",
      "case_id": "W1-R3-02"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-O3",
      "case_id": "W1-R3-03"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-O3",
      "case_id": "W1-R3-04"
    },
    {
      "namespace": "Z1",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W1",
      "scope": "W1-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W1",
      "operation_id": "W1-O3",
      "case_id": "W1-R3-05"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-DEV-01",
      "case_id": "W2-DEV-01"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-DEV-02",
      "case_id": "W2-DEV-02"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-OPS-01",
      "case_id": "W2-OPS-01"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-OPS-02",
      "case_id": "W2-OPS-02"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-EFFECT-01",
      "case_id": "W2-EFFECT-01"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-AUTH-01",
      "case_id": "W2-AUTH-01"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-RUNNER-01",
      "case_id": "W2-RUNNER-01"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-DELTA-01",
      "case_id": "W2-DELTA-01"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-R3-01",
      "case_id": "W2-R3-01"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-R3-02",
      "case_id": "W2-R3-02"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-R3-03",
      "case_id": "W2-R3-03"
    },
    {
      "namespace": "Z2",
      "project_id": "FHS-5_PLP",
      "subject_id": "FHS-5_PLP/W2",
      "scope": "W2-NF-01",
      "profile": "GENERIC_CODEX_NATIVE_FIRST",
      "wave": "W2",
      "operation_id": "RUN-R3-04",
      "case_id": "W2-R3-04"
    }
  ],
  "work_order_counts": {
    "Z1": 13,
    "Z2": 12
  },
  "target_case_ids": [
    "W1-API-01",
    "W1-ABI-01",
    "W1-ABI-02",
    "W1-R3-01",
    "W1-R3-03",
    "W1-R3-05",
    "W1-HOST-02",
    "W1-HOST-03",
    "W1-SEC-01",
    "W2-AUTH-01",
    "W2-DELTA-01"
  ],
  "external_seal_ref": "EXTERNAL_RECORD:ADOPTION_RECEIPT_B.json (fixes exact 04 SHA; not embedded)",
  "supersedes": {
    "revision": "r7-candidate-20261203",
    "path": "FHS-5_PLP_PH01_W0-W4_MP/FHS-5_PLP_PH01_W1_B0-MP_r7/04_SOURCE_MANIFEST.json",
    "manifest_sha256": "eba46f097b2f1912fa55f799f4f30ad6c8ce38e07e1c48d9cb2af907b45f8bfa",
    "bytes": 64555,
    "note": "immediate authoring candidate; historical adopted r2-adopted-20261130 (04 d4b62b16…, 42,875 B) retained"
  },
  "local_binding": {
    "S": {
      "path": "C:\\Users\\user\\Downloads\\FHS-5",
      "observed": true,
      "role": "READ_ONLY_SOURCE_ROOT"
    },
    "R": {
      "path": "C:\\Projects\\Agent_Workspace\\FHS-5_Workspace",
      "observed": true,
      "writable": true,
      "note": "2026-12-03 authorised write probe under R\\work succeeded; delivery root writable"
    },
    "W": {
      "path": "C:\\Projects\\Agent_Workspace\\FHS-5_Workspace\\worktrees\\b0-r2-20261201",
      "observed": true,
      "head": "e059a04ec8612da7820e300fbadd8fa6fb3ec302",
      "branch": "codex/w1-b0-r2-20261201",
      "note": "HEAD/branch verified 2026-12-03; code pins under PH02_HISTORICAL/FHS_B0_B1"
    },
    "repo": {
      "repository": "shw097-team/FHS-5",
      "branch": "codex/w1-b0-r2-20261201",
      "head": "e059a04ec8612da7820e300fbadd8fa6fb3ec302",
      "main": "307f88367d4e93ccea66db0f253fff2b995437c4",
      "status": "LIVE_VERIFIED_20261203 (ls-remote); delivery branch separate"
    }
  },
  "doc_check": {
    "run_id": "b0mp-r8-20261203",
    "status": "PASS",
    "checks": {
      "pack_files": "4/4",
      "assets": "22/22",
      "source_refs": "52/52 MATCH_PIN (R4-DISCUSS locator repaired)",
      "work_order_unique": "25/25",
      "strict_json": "dup/NaN rejected",
      "selector_negative": "0/2 rejected",
      "tamper": "pack/asset flip/swap rejected",
      "body_derived": true,
      "adoption_receipt": "EXTERNAL:ADOPTION_RECEIPT_B.json"
    },
    "scope": "document/JSON/selector/asset/readback only; product C/H NOT_RUN",
    "independent": "AUTHOR_SIDE_READBACK_ONLY (not external independent)",
    "evidence": "E02_檢測驗收暨主用宣達.md",
    "note": "adoption B materialised; product acceptance NOT_CLAIMED"
  },
  "unbound": [
    "host",
    "policy_epoch",
    "acl_protected_effect",
    "principal_protected_effect",
    "oracle_realization_executable",
    "case_runner_13",
    "w2_issued_grant",
    "distinct_checker_principal",
    "w1f_e01_e02",
    "w0f_canonical_05_e01_e02",
    "t3_local_bytes_pc10_ledger",
    "matrix_118",
    "b4_n07_09_b2_wm2e",
    "version_drift_w_code",
    "adoption_A_future_deltas"
  ],
  "claim_ceiling": {
    "doc_delivery": "ADOPTED_AND_DELIVERED",
    "doc_check": "PASS",
    "construction_readiness": "PRIMARY_EXECUTABLE",
    "adoption": "ADOPTED_B",
    "product_execution": "NOT_RUN",
    "independent_acceptance": "NOT_CLAIMED",
    "release": "NOT_CLAIMED"
  },
  "digest_contract": {
    "file_sha256": "sha256 over exact bytes; LF preserved, CRLF not normalized",
    "pack_files": "00-03 only; 04 excluded",
    "assets": "all files under assets/",
    "manifest_self_hash": "EXTERNAL_RECORD_ONLY",
    "source_set": "sha256(join(sorted(id|sha256|bytes),LF))",
    "source_set_note": "sha256 of LF-joined sorted \"id|sha256|bytes\" lines; no trailing LF",
    "source_set_value": "2580714eb72b6a64287ad414563c31e135b8cfa305d831406ad6fbe9e9ec0fe6",
    "source_set_count": 52
  },
  "manifest_self_hash": "EXTERNAL_RECORD_ONLY",
  "compatibility": {
    "Z1_schema": "FHS5.PLP.W1.SourceManifest@2",
    "B0_schema": "FHS5.PLP.PH01.W1.B0MP.SourceManifest@1",
    "accepted_by": {
      "Z1": [
        "g3pack.load_pack",
        "g3pack.verify_pack",
        "g3pack.select_work_order",
        "tpm_contracts_nf.build_contracts",
        "tpm_contracts_nf.review",
        "body_resolver"
      ],
      "B0": [
        "direct strict read",
        "hash checker"
      ]
    },
    "rejected_by": {
      "Z1": [
        "nf_reader.inspect_package",
        "bridge_nf.inspect_package",
        "guide_nf.inspect_guide_request",
        "w1_consumer.consume"
      ],
      "B0": [
        "nf_reader.inspect_package",
        "nf_reader.inspect_generic",
        "bridge_nf.inspect_package",
        "guide_nf.inspect_guide_request",
        "tpm_contracts_nf.build_contracts"
      ]
    },
    "first_fail": "SCHEMA_UNSUPPORTED",
    "repair": "B0-BUILD-01/02/03/04",
    "lookalike_copies": {
      "note": "同名副本可能非 pinned 版本",
      "examples": [
        "20_W2_PACK_HERMES_FINAL_20261126 tpm_contracts_nf 20111",
        "nf_reader 24272",
        "w2_receiver 9336"
      ]
    }
  },
  "build_backlog": [
    {
      "id": "B0-BUILD-01",
      "artifact": "b0_g3_consumer.py",
      "for": "C1/C8",
      "base": "g3pack + body_resolver",
      "acceptance": "Z1 @2 case receipt; wrong SHA -> SOURCE_INTEGRITY_FAILED; no canonical write"
    },
    {
      "id": "B0-BUILD-02",
      "artifact": "b0_g3_bridge.py",
      "for": "C3/C4",
      "base": "g3pack texts + body_resolver.parse_clauses",
      "acceptance": "four APIs; full body/span; read_only=true; wrote_bytes=0; path/UTF8/dup/oversize NEG"
    },
    {
      "id": "B0-BUILD-03",
      "artifact": "b0_b0mp_projection.py",
      "for": "C5/C8",
      "base": "04 + 00 locators + nf_reader generic schema",
      "acceptance": "projection read by nf_reader.inspect_generic; wrong SHA -> SOURCE_DIGEST_MISMATCH; no ABI switch"
    },
    {
      "id": "B0-BUILD-04",
      "artifact": "b0_case_consumer.py",
      "for": "C2/C8",
      "base": "02_OVQP 11 cases + assets",
      "acceptance": "case checklist from 02; ORACLE_DRIFT on wrong asset; W2 scope W2-NF-01 READ"
    },
    {
      "id": "B0-BUILD-05",
      "artifact": "b0_guide_verifier.py",
      "for": "C4",
      "base": "guide_nf.reconcile_guide_delta",
      "acceptance": "verified=true only two independent periods; None/caller bool/foreign -> DELTA_UNVERIFIED"
    },
    {
      "id": "B0-BUILD-06",
      "artifact": "b0_trace_projection.py",
      "for": "C2",
      "base": "tpm views + source refs",
      "acceptance": "bidirectional source->requirement->case->view; dangling -> TRACE_DANGLING"
    },
    {
      "id": "B0-BUILD-07",
      "artifact": "b0_case_runner.py",
      "for": "Q1-Q7",
      "base": "13 cases + original oracles",
      "acceptance": "original kind/first_fail; observer positive control; no forced executable=true"
    }
  ]
}
```

---

## 附錄｜資產清冊（22 件，exact bytes）

| path | case | role | bytes | SHA-256 |
|---|---|---|---:|---|
| `assets/fixtures/W1-API-01.json` | W1-API-01 | fixture | 768 | `5d94e2ddb9cce903900b66ba55e03cf434d899eab321914c0d87ce0817bf0745` |
| `assets/oracles/W1-API-01.json` | W1-API-01 | oracle | 520 | `0d3c5e3256dd4c6cfba30788c5c875222efa0fea50b5d1f842f09fd01ef97443` |
| `assets/fixtures/W1-ABI-01.json` | W1-ABI-01 | fixture | 822 | `a0e18b8bfabc41c97d7b2ab368cbda5e6e310d35fd2713cbde4e62868b4de196` |
| `assets/oracles/W1-ABI-01.json` | W1-ABI-01 | oracle | 565 | `09e608cd0fae844eac6caac5e5ed5d8f100b1ef484c9f1d21066305865867f19` |
| `assets/fixtures/W1-ABI-02.json` | W1-ABI-02 | fixture | 800 | `9a62f6d1912f1ebf707202882c47916f4e9bcae1420a820fa031358a022f9ae6` |
| `assets/oracles/W1-ABI-02.json` | W1-ABI-02 | oracle | 549 | `ea236a6629f8f12222f5d90140a9d2362488b8449da998b4f1d6f1ed6ec90c2f` |
| `assets/fixtures/W1-R3-03.json` | W1-R3-03 | fixture | 879 | `066909b9f3228bca6064a0e4437e3e06183b2e63806ab6653a2323038e0a42ba` |
| `assets/oracles/W1-R3-03.json` | W1-R3-03 | oracle | 557 | `ce7e1e2092f85091bf9e95337092de7af4b1df8e1e81e1718815007df5ed6caa` |
| `assets/fixtures/W1-R3-05.json` | W1-R3-05 | fixture | 769 | `59552d7790f88b818f79883d42a5894dfc8a295b80957c5d2eff06ce3f592da2` |
| `assets/oracles/W1-R3-05.json` | W1-R3-05 | oracle | 557 | `1c6ccd0a53d14f40058fef76ee51d89762c00290280333e3b452c37d43f10b45` |
| `assets/fixtures/W1-R3-01.json` | W1-R3-01 | fixture | 796 | `c786785e330bf09060b60fe9e8767f637345331f51ab512f1e00a59d210d54bf` |
| `assets/oracles/W1-R3-01.json` | W1-R3-01 | oracle | 519 | `6f256ac33dafe2a7c21d7cb5a39c099578ba60427d03d280c6923277877d4be3` |
| `assets/fixtures/W1-HOST-02.json` | W1-HOST-02 | fixture | 786 | `9159143898ac741d8726390d60e776d3065ab40e7cfd3d48027d861c6f5ccea9` |
| `assets/oracles/W1-HOST-02.json` | W1-HOST-02 | oracle | 551 | `0af129228279a3b0fa80bd00a696175c6aa649ac7ad2e5f239b434ae0ffaa9fe` |
| `assets/fixtures/W1-HOST-03.json` | W1-HOST-03 | fixture | 739 | `1d7de26b5528bf6819d9647d52cc54e6c40c1b9adafb752f216422e6d41cc1a6` |
| `assets/oracles/W1-HOST-03.json` | W1-HOST-03 | oracle | 545 | `f91f4fbb09a9c66c2f6f6aee9848f9774bc98d3a1c9195c48c6d95aabb55cf6f` |
| `assets/fixtures/W1-SEC-01.json` | W1-SEC-01 | fixture | 774 | `3a0c56efde4454937375624e485e92f975f68e4862d10b9de4bc8e7c5ab0fc67` |
| `assets/oracles/W1-SEC-01.json` | W1-SEC-01 | oracle | 568 | `284675cc464e870b419ffe5e5cec54a9a252cffcf5238b32c020d5b5b45fc82d` |
| `assets/fixtures/W2-AUTH-01.json` | W2-AUTH-01 | fixture | 893 | `80502748eece6d9619adb03228740f04f60dfe3fc918b22f75d19520d99045fa` |
| `assets/oracles/W2-AUTH-01.json` | W2-AUTH-01 | oracle | 880 | `6365e89546a7cd9755d78e03d27589c16e6a1bb4d17ee6b47a7008207e644b5f` |
| `assets/fixtures/W2-DELTA-01.json` | W2-DELTA-01 | fixture | 3521 | `cb61b06f00559edcfa4d8fbc43c6fa812d4aa3cb1e19c65b1d5dac1bfe5e07ca` |
| `assets/oracles/W2-DELTA-01.json` | W2-DELTA-01 | oracle | 1221 | `155dc1054bcc6a79d7c981a48abd4778618fa314ecfbbb443815ee15dcd293b5` |
