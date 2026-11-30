# 00｜ORSP_INDEX — FHS-5_PLP_PH01_W1_B0-MP

`FHS5-PLP/PH01/W1/B0-MP` · `r2-adopted-20261130` · `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION` · `B0_CONSTRUCTION_CONTRACT_PRIMARY` · 產品 ABI 仍原六檔

本檔是本輪 B0 施工包的**規格入口**，不是第二冊 W1M，也不是採納決議或執行紀錄。它把《FHS-5_PLP_PH01_W1_B0-MP_藍圖》（B0BP）§09/11、A4 §9.4、PH01、W0-MP 04、W1M GEN4-r2 §09 所指的 active closure，落到可被具權 CODEX Native 讀取的原義、來源、Oracle、WorkOrder 與止界。原 W1 六檔仍是主用；本包只作 DRAFT／shadow 施工候選。

---

## 1｜文件身份、法位與 claim ceiling

| 欄 | 值 |
|---|---|
| 文件 ID | `FHS5-PLP/PH01/W1/B0-MP` |
| revision | `r2-adopted-20261130`（supersedes `r1-candidate-20261130`） |
| 法位 | B0 施工包主用文件（document contract）；B0 施工合同 primary；**產品 ABI／產品 canonical 仍原六檔** |
| 上位 | G《FHS-5_GEN4_重構方案_r2》→ A4 §9.4 → PH01 §05.8/§11.5.3 → W0-MP 04 → W1M GEN4-r2 §09 |
| 直接編製合同 | B0BP §03/§04/§07/§09/§11 及附 B/D/F |
| 採納 | `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION`；`adoption_ref=deliveries/FHS-5_PLP_PH01_W1_B0-MP/r2-adopted-20261130/ADOPTION_RECEIPT.json`（外置，後生）；決策來源＝本輪 Human Owner 明示授權；範圍＝PH01/W1/B0 document＋B0 施工啟動 |
| 文件交付 | `DOC_DELIVERY=COMPLETE`（五檔＋22 assets＋E01/E02＋兩 ZIP；見 E02 §9） |
| 文件檢查 | `DOC_CHECK=PASS_FRESH`（run `b0mp-r2-20261130`；本輪獨立 fresh readback，見 E02） |
| 施工就緒 | `CONSTRUCTION_READINESS=READY_FOR_B0_CONSTRUCTION`（C2 與 C1 selector 現可直接跑；C3／C4／C8 先做具名 B0-BUILD-01..05；無隱藏硬缺口，見 §11） |
| 產品執行 | `B0_PRODUCT_EXECUTION=NOT_EXECUTED` |
| 獨立接受 | `INDEPENDENT_ACCEPTANCE=NOT_CLAIMED` |
| 發布 | `LOCAL_ADOPTED`；`REMOTE_READBACK=SEE_E02`（不在此自填 commit／PR 結果） |

**Claim ceiling**：本包可支撐「依 00/01/02/04 在具權環境啟動受界 B0 施工」，並已把 C3／C4／C8 的 schema 不相容轉成可開工、可驗收的具名 build task。它不可支撐 W1 全波、PH01 MVP、Checkpoint A、W2 效果、Release，亦不可用本包任何文字替代原 Checker／Consumer／Owner acceptance。B0 真 C/H 只能由下一輪真跑產生。

---

## 2｜本地可讀性與現況（T1 實查）

本輪在具本地檔案讀取的 GPT WORK 執行；實際读到下列根與身份。絕對路徑只作現地 context，不作可攜 locator。

| 根／物件 | 本輪 actual（2026-11-30，具權 PowerShell） | 證據 |
|---|---|---|
| `S`＝`C:\Users\user\Downloads\FHS-5` | 存在；22 個主源與 Z1／Z2／W 入口均可定位；本包所有 source locator 以本根為準 | 目錄實讀；§3 逐檔 SHA |
| `R`＝`C:\Projects\Agent_Workspace\FHS-5_Workspace` | `HEAD=60fdfd11f25fa7eef19aba561ea5541af4d9287d`、`tree=03cdbdca2c3354eb5409ffe370bf88e47db3cd03`、branch `codex/s1-w0-w2-dd-primary-20261126T214500`；dirty：1 個 modified（`SST_PH01_W0_B0_R3_20261127/70_PUBLISH/PUBLISH_READBACK_r34.json`）＋多個 untracked（含 `FHS-5_PLP_W0-W2_..._FINAL/`）；不改他人 dirty | `git rev-parse`／`status --porcelain=v2` |
| `W`＝`R\worktrees\g3-20261127` | `HEAD=f9a2a87b0fb02835fde32cc1bf4c46235019d889`、`tree=06655eae8d3a80eed522dd32acd31f3e861f5ccc`、branch `codex/w0-w2-g3-native-20261127`；dirty：1 個 untracked `G3_20261127/runs/w0_close_20261127/agents/`；不覆寫 | `git rev-parse`／`status --porcelain=v2` |
| `origin` | `https://github.com/shw097-team/FHS-5.git`；`refs/heads/main=c2d8084ba24dd8df3fa62259bba496f4fb9caa85`；`refs/heads/codex/w0-w2-g3-native-20261127=f9a2a87b0fb02835fde32cc1bf4c46235019d889` | `git ls-remote` |
| Git CLI | 本輪具權 shell 可用；Git `2.53.0.windows.1`；Python `3.11.9`；PowerShell `7.6.9` | 實跑 |
| principal／ACL | `DESKTOP-57EO414\user`；R／W ACL 對 `Authenticated Users`、`CodexSandboxUsers` 為 Modify（inherited）；Administrators FullControl | `whoami`／`Get-Acl`；不含 secret |
| `G3_CURRENT.json` | `state=CANDIDATE_NOT_PROMOTED`；W0 `W0_DONE 44/44 (scoped)`；W1 `SCOPED_PARTIAL 12/13; ECP 51 observed/10 NOT_ADMITTED`；W2/W3 `NOT_ADMITTED` | 檔案實讀 |
| `W2_CURRENT.json` | 主用 `36_W2_S2S3_FINAL_CODEX_20261127`；pack manifest `911d06c9…`；writer 到期 `2026-11-27T23:59:59+08:00` | 檔案實讀；不得延展 |
| 原 W1／W2 pack | R 的 `...FINAL/01_BODY` 六檔與 26／25 assets 可讀；Z1 05 `f00b4ee9…`、Z2 05 `7bdc4a0a…` 與錨點一致；`g3pack.verify_pack` 兩包 `ok=true` | §3；E02 §5 |

歷史 `S`＝`C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04` 只作 GPT WORK 當時語料根，**本輪不再作 FHS-5 locator**；本包所有原義改由 `S`（Downloads）＋`R`／`W` 的 exact bytes 取得。

未取得：Host 實際七階段 served／consumed、policy epoch、W1F E01/E02、W0F canonical 05/E01/E02、118 matrix、T3 local bytes、PC10 完整 ledger、B4/N07–09/B2/WM2E 原件。這些缺失只停受影 claim；其他文件與 B0 開工工作照常。

---

## 3｜來源綁定（本地 raw bytes 實算）

以下 22 個主源在本機 `S`／`R`／`W` 以 exact bytes 重算 SHA-256，**22/22 與 B0BP 附 A 錨點一致**；另加本控制包 00–03（MP00–MP03）與 Z1／Z2 成員、W code entry。`04_SOURCE_MANIFEST.json` 的 `source_refs` 共 43 筆（22 主源＋12 Z 成員＋9 W code），本輪逐筆重算 43/43 MATCH。`Z`（258,622 B ZIP 本體）未在本機找到同 bytes 容器，但其展開成員 W1／W2 六檔 12/12 與 Z1/Z2 05 raw SHA 一致，故以「成員級綁定、容器級未觀測」分帳。`W1BP` 的實際路徑為 `S\FHS-5_PLP_WM\OLD\FHS-5_PLP_PH01_W1M_藍圖.md`（189,537 B，`d06375ad…`），不是 `W1F`。

| ID | 檔名（root alias） | bytes | raw SHA-256 | 本地 |
|---|---|---:|---|---|
| G | `FHS-5_GEN4_重構方案_r2.md`（DL） | 164,593 | `6e58407b8e53042c1c5ee2308f92d98c2eb0b27f76992b0c557fb6f3e34c0edd` | MATCH |
| A4 | `FHS-5_PLP_PROG_全PROJ_GEN4重構_ADR.md`（DL） | 361,756 | `235e6ac23221909dec510d46f805308856912a53c4a515fee8383710cb95b3ee` | MATCH |
| PH | `FHS-5_PLP_PH01.md`（DL） | 96,825 | `0e075721d85b53f167cc43b58666a28684b3ec81d9e1d8855142539d4b3c9735` | MATCH |
| W0F | `FHS-5_PLP_PH01_W0-MP_完整實質正文.md`（DL） | 81,477 | `086b170b0ed2f38c45884cb9fc157b8646fead97e63393a53424b01264547d9c` | MATCH |
| W1F | `FHS-5_PLP_PH01_W1M_GEN4-r2.md`（DL） | 115,149 | `c1f46c8aaa0faf9d621931b7856c300864ff1c4e7cfe6ed4fc0cd768c14d1a51` | MATCH |
| W1BP | `FHS-5_PLP_PH01_W1M_藍圖.md`（DL） | 189,537 | `d06375adfe951ce2f0c02a4bb7e2ec71c84da1d7b96ce640b40116b9d222538e` | MATCH |
| B0BP | `FHS-5_PLP_PH01_W1_B0-MP_藍圖.md`（DL） | 179,922 | `7a35d572f3ba31f960dc507dd5ccf96dec7d2caa6f349eb7b976c23afffd5703` | MATCH |
| D | `FHS-5_GEN4_討論r2.md`（DL） | 416,256 | `10ac6931f2ee3e9e0b0145fabf06d80b194f1664f432702c9457aa70eec48d78` | MATCH |
| O | `OAEA_藍圖_v3.0_r2.md`（DL） | 865,447 | `0dfc1db96755273424667a2462c0424dbe5b1391e89cb005cb3d0cdfcac83ef1` | MATCH |
| P | `FHS-5_W0_當期未閉合項目定向解阻…方案.md`（DL） | 47,479 | `326f74b5b8aa38e722433b88da2f8aaef9da8310e80d93ca57725fd5c047bd8c` | MATCH |
| K | `FHS-5_W0_本地CODEX_最小執行控制包.md`（DL） | 20,031 | `e4d800dcfb6a77a1cc0c9ec9c3c69c9ce91b84c0b0eca79fb0ba9880e4e3c507` | MATCH |
| H | `FHS-5_W0_結案_任務交接報告.md`（DL） | 94,641 | `67d2b44d4d32247c1ac980d65a6425e81165792ee88e8c51f105e2366ebc3571` | MATCH |
| E | `FHS-5_W0_結案_執行紀錄.md`（DL） | 569,611 | `ac2e2278a23cb98177dd1f97465170116f175e64698fc6792afe70c4eb001ae9` | MATCH（未逐 raw 讀） |
| M0 | `FHS-5_PLP_W0M_第三代Native-first_完整實質正文.md`（DL） | 48,986 | `3040d6a2b0b7f563c65434e5cddba33ab3118d93cbfdcdb25e741b3896b6e8db` | MATCH |
| M1 | `FHS-5_PLP_W1M_第三代Native-first_完整實質正文.md`（DL） | 48,012 | `a0d008054de83c865103c8f62e41a6cbc5fe6a8f871c8dfae74b37b13c633c00` | MATCH |
| M2 | `FHS-5_PLP_W2M_第三代Native-first_完整實質正文.md`（DL） | 42,426 | `faf471a50c941bd10848f80b10397add61b6ebe982ce5185c307471b666ed0ea` | MATCH |
| N00 | `FHS-5_PLP_PROG-00_CODEX-NATIVE-FIRST_完整實質正文.md`（DL） | 126,626 | `cdd1d76ec20fad19bff96153b11a65a1d0ba98074e4d68d2abfaae5a72c89797` | MATCH |
| N01 | `FHS-5_PLP_PROJ-01_CODEX-NATIVE-FIRST_完整實質正文.md`（DL） | 68,023 | `aa823374dabce5218611a248fda3c8f68a7f0b0d6b51ffa2e4915f7aec4d0392` | MATCH |
| N02 | `FHS-5_PLP_PROJ-02_CODEX-NATIVE-FIRST_完整實質正文.md`（DL） | 65,006 | `37022f33e5a67ad3165b0a47d36b359255f13719047fa71508e2b80624fc3884` | MATCH |
| N03 | `FHS-5_PLP_PROJ-03_CODEX-NATIVE-FIRST_完整實質正文.md`（DL） | 56,268 | `a13a9df4252a557a3e246035f136295fe1cad5990e828f9ec3d5df083307db98` | MATCH |
| N04 | `FHS-5_PLP_PROJ-04_CODEX-NATIVE-FIRST_完整實質正文.md`（DL） | 57,182 | `fb529a784b7d929f15a23ed63ea82b7d5f5117e927311b1f164eb005da469323` | MATCH |
| N05 | `FHS-5_PLP_PROJ-05_CODEX-NATIVE-FIRST_完整實質正文.md`（DL） | 67,845 | `794d91cc8080715886d5dc30b92e74b1f123fbe0aee47256bf1e84d749648dfe` | MATCH |
| MP00 | 本控制包 `00_ORSP_INDEX.md`（DL） | 14,921 | `4d1e3a4a53aa9c8d70d3c21f37a179e19b6748808e9be8e25b32e473c8e259ed` | MATCH |
| MP01 | 本控制包 `01_RECP.md`（DL） | 12,274 | `23722fdef63a5fcefaf1cf4abee2a8e61ad6982d8b7b0434f67f7652a45ad5be` | MATCH |
| MP02 | 本控制包 `02_OVQP.md`（DL） | 10,811 | `5367eae2c1f2aeb23e514dd50f9ac3f1ef7877824a42e5aae0e9eaa592e0a460` | MATCH |
| MP03 | 本控制包 `03_START_THIN_PROMPT.md`（DL） | 2,810 | `261b7497b0fedbc838b34cdb12db7e77b311c441aeda66b4f872b04ab23d80de` | MATCH |
| Z1 | 原 W1 六檔（R `...FINAL/01_BODY/FHS-5_PLP_W1_NATIVE_FIRST`） | 6檔＋26 assets | 05＝`f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc` | 6/6＋26/26 MATCH |
| Z2 | 原 W2 六檔（R `...FINAL/01_BODY/FHS-5_PLP_W2_NATIVE_FIRST`） | 6檔＋25 assets | 05＝`7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0` | 6/6＋25/25 MATCH |

Z1 成員 raw SHA（本機重算）：

| 成員 | bytes | raw SHA-256 |
|---|---:|---|
| `00_W1_PI_PD.md` | 43,853 | `9c675eaad7b147b4cf854fc97e2c79d387418b87068f34f4185f2b130a46780d` |
| `01_W1_DEV_ECP.md` | 25,875 | `6e1652cd14a0b5a278690ed45d50ec7c9b8b5a80b0629e4b65af27828ba2664a` |
| `02_W1_OPS_ECP.md` | 16,267 | `7bb35da7276de8e552fd8f7a315cd704495b77eb1401f8ddde65452658255ecd` |
| `03_W1_TQAEP.md` | 25,102 | `9058d7a2c7e1bf00734c3b15526ceff052390b7747bfbb132018cc9fa0b112e2` |
| `04_W1_START_THIN_PROMPT.md` | 2,030 | `93c17ddf1ee8a8131ecebcfcac40e51fb4c5753732ed065e1adba94ee05ba7ad` |
| `05_W1_SOURCE_MANIFEST.json` | 19,648 | `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc` |

Z2 成員 raw SHA（本機重算）：

| 成員 | bytes | raw SHA-256 |
|---|---:|---|
| `00_W2_PI_PD.md` | 70,727 | `a8e0eaea311a2b6d9723b6ee68e6533d11f59b274563c2313cf04a3f01a75902` |
| `01_W2_DEV_ECP.md` | 27,600 | `90f6cfc2b20046d1a793112b2f0f8c8d2e5e6eb5f6f013434b5b4e0d6e2641a7` |
| `02_W2_OPS_ECP.md` | 24,678 | `f4e5424c6d40e8af832df44d9e5190fefe5ec2a7fc73ba904c59b026f8e2c745` |
| `03_W2_TQAEP.md` | 28,297 | `f45475d0069d076142310a637c5cba792e489e26300f924c0e63c3cd319e4a18` |
| `04_W2_START_THIN_PROMPT.md` | 2,255 | `9f473398f8e1695ee76d9270c14613ffd49e253de74f590268966ebc9a313e8e` |
| `05_W2_SOURCE_MANIFEST.json` | 19,147 | `7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0` |

**同一 ID 不同義**：M1／W1F／Z1 同用 `W1-*` 前綴但 namespace 不同；W2 manifest `subject_id=FHS-5_PLP/W2/CONTROL_PACK` 與 W2 WorkOrder `subject_id=FHS-5_PLP/W2` 也不同。本包所有 join 以 `namespace＋source_raw_sha＋original_id` 為鍵，不按名稱合併。

---

## 4｜W0 真輸入與 `W0_INPUT_PARTIAL`

W0 輸入只取**原 inner payload**，不把 W0F 單檔 envelope 當 reader 格式；W0F 是本包可讀的完整實質正文與 pins 載體。

| 物件 | 原身份 | 用法 | 不可推論 |
|---|---|---|---|
| inner handoff | `C/09_DELIVERY/W0_HANDOFF.md`；3,859 B；`20b82d765425f9761437b14f562cc507d4d5ebb0456568d708351177d14e69c5` | C1 真輸入 | 非 W1 grant |
| P8 | `C/07_CONSUMER/runs/20261128T000245-5dc3792c/receipt.json`；`1b4bbcc96df5ecde55dcf5c8337b493fbf5fff13b09e053d83ab021dd2e2a63c`；863 checks；consumed／validation true | C1 POS 錨 | 非 754 全量、非 W1 全波 |
| checklist | `U/w1_out_pos/w1_checklist.json`；44 items；`96e66d6fd7901007cbdd8d7855a49a498a5bcf9e0fd58fb28f2c92242ab1d318` | C1 解析／使用 | 44 item ≠ 44 PASS |
| consume receipt | `U/w1_out_pos/consume_receipt.json`；`cc872413ef62dde438efdc382994af83645693099d9986b53902a287e6d7166a` | C1 readback | 非完整產品 |
| evidence | `12ddc3c3f9b6805d1c9657e2e110a5ef87231bd6b78c090b1d94c6ad3fc0e26a` | W0 Post pin | 非本輪重算 |
| Oracle | `112f2902656f1122720ef275ac954e3422f896267f144f27d321fa138be382c6` | 原 expected | 不可改 |
| actual 05 | `e3772aeed0ac1460a55b5c3659eda3d939a01ad393926b74a3d552ec7b0b97d8` | W0 pack identity | 非 adopted 05 |
| amendment | `c9b1ca9bbcd5ce87fdbcb0fc373cb8c36d1ad8d404b55c4f7311fc6c2bbddfd5` | 原 amendment | 非新收斂 |
| candidate／preimage | `bb66a276aae8c5d6aef549832c523587fc47d247`／`5eab43de2d3f67d6afbb1c5f6bc390e2c391da36` | LastGood | 本輪未重建 |

**Partial**：`W0_INPUT_PARTIAL` 成立。H01（final cohort 無分立核銷）、H02（observer／byte NEG 下游正控不足）、H03（final wrong-pin 未證）、H08（10 空 raw_refs 的 Case Owner sufficiency）等只停受影 C1/C7 claim；C2–C5 可用獨立合法 Z1／Z2 材料。W0 的 T3 702/811、P8 863、Checker 803 是不同 cohort，不得相加或互相替換。

---

## 5｜Active closure（C1–C5＋必要 C6–C8）

以下 `ACTIVE` 是 B0 當批路由，不是新產品 enum；原 W1 分母不縮。每個 active entry 的最低 join 欄為 `namespace, source_raw_sha256, original_id, clause_or_child, kind, scope/profile/host`。

### 5.1 C1 — W0 source／P8 真消費與原 W1 identity

| 欄 | 內容 |
|---|---|
| 原 ID | `W1-CODEX-01`、`W1-ACC-01/12`；Z1 `W1-A01/A05/CODEX-01`、`W1-R3-01`、`N11`；Z1 `DEV-PRE-01/02`、`DEV-OP-01/06`、`DEV-RB-02` |
| 精確來源 | Z1 00 §3 L198–229（ACC）；Z1 03 §1 L116–149（`W1-R3-01`）；Z1 01 L128–129/L145–146/L156–157（DEV rows）；W0F 04 A–C L916–964 |
| 原義務 | 以 P8 原 bytes 驗 receipt／scope／handoff；44 checklist 真 parse／use／readback；source identity 與 workspace drift 分帳 |
| 原 expected | P8 863、`consumed=true`、`validation_ok=true`；checklist 44 items；consume 44 readback；`W1-R3-01` 5+1＋assets 全 match |
| 原負例 | 錯 Oracle pin → `PIN_MISMATCH_ORACLE`；receipt byte 改 → `RECEIPT_SHA_MISMATCH`；locator 越界 → `RECEIPT_LOCATOR_OUTSIDE`；錯 scope → `SCOPE_MISMATCH`；partial → `HANDOFF_INCOMPLETE`；stale receipt → `AUTHOR_REVIEW_PARTIAL`／`SOURCE_IDENTITY_HOLD` |
| Oracle／asset | `assets/fixtures/W1-R3-01.json`（796 B，`c786785e…`）／`assets/oracles/W1-R3-01.json`（519 B，`6f256ac3…`）；P8／handoff 為原位 ref，不複製 |
| WO | `W1-O3`／`W1-R3-01`（七鍵見 5.9） |
| 依賴 | W0 handoff／P8／checklist／consume；原 W1 05 `f00b…`；本包 §3 |
| B0 退出 | 同 bytes 真 parse/use/readback；錯 pin/scope/partial typed 拒；否則 `C1_PARTIAL` |
| 現地實測 | `w1_min_consume.py` CLI 實際存在（`--handoff --root --repo --out-root --scope --receipt --expected-receipt-sha`）；P8 863／`consumed=true`／`validation_ok=true`、handoff 3,859 B、checklist 44 已重算。**`w1_consumer.py` 對 Z1 `FHS5.PLP.W1.SourceManifest@2` 實跑回 `SCHEMA_UNSUPPORTED`（exit 2）**；C1 的 W0 consume 仍用 `w1_min_consume`，Z1 新式 consumer 由 B0-BUILD-01 建。 |
| 剩餘 → B1 | W0 非依賴 HOLD、final independent acceptance、完整 44 逐義 |

### 5.2 C2 — TPM／Reviewer 兩真包三 SPEC／四契約

| 欄 | 內容 |
|---|---|
| 原 ID | `FUO04/05`、`W1-ACC-02/03/04`、Z1 `W1-A02/A05/CODEX04/05`、`N01`；Z1 `DEV-PROH-01/02`、`DEV-POST-02/03`、`DEV-RB-01` |
| 精確來源 | W1F §04.1 L377–416；Z1 00 §6.1 L289–296；N01 §02 L127–156、§03 L157–192、§07 L287–350；Z2 00 §2 L252–318、§4 L396–433 |
| 原義務 | 同一 work identity 產三 SPEC（Product／Architecture／Program）＋四類契約（PI_PD／DEV／OPS／TQAEP）＋五 views；兩包各自 source／manifest／case set／consumer；Reviewer 唯讀、八欄 Finding、雙向 TraceGraph |
| 原 expected | 兩 subject 各自完整 A+B/Child/NEG/Exception；`review` 真 Finding（缺 B／無源 hard／錯 bytes／假 authority）；`SUBJECT_WRITE_SET=[]` |
| 原負例 | 缺 B → `REQUIRED_CHILD_MISSING`；無源 mandatory → `UNSOURCED_REQUIREMENT`；錯 bytes → `SOURCE_DIGEST_MISMATCH`；假權限 → `FALSE_AUTHORITY`；Reviewer 改 subject → `ROLE_OVERREACH` |
| Oracle／asset | 第二包材料 `assets/fixtures/W2-AUTH-01.json`（893 B，`80502748…`）／`assets/oracles/W2-AUTH-01.json`（880 B，`6365e895…`）；只作 READ/DRAFT 材料，不執行 `RUN-AUTH-01` |
| WO | Z2 `RUN-AUTH-01`／`W2-AUTH-01` 只作原 selector 對位；B0 不派 effect |
| 依賴 | Z1 05／Z2 05；`tpm_contracts_nf` 六欄 work identity；原 13／12 案 |
| B0 退出 | 兩包 distinct；真三 SPEC／四契約／五 views；真 negative finding；no-write 可量測 |
| 現地實測 | `tpm_contracts_nf.build_contracts(Z1, identity)` 與 `review` 已實跑成功：五 views（PI／PD／DEV／OPS／TQAEP）、`review.checks=256`、`findings=[]`、`wrote_bytes=0`。**實際輸出無 `subject_write_set` 欄、無 `tracegraph` 欄**；no-write 以 `wrote_bytes=0`＋前後 hash 量測；TraceGraph 由 B0-BUILD-06 建。identity 必須用 Z1 自己的 `batch_id=FHS-5/W1`（不是 `B0`），否則 `IDENTITY_MISMATCH`。 |
| 剩餘 → B1 | 全量 PI clauses、其他 Case、Reviewer 獨立 principal、TraceGraph |

### 5.3 C3 — Bridge 四 API 與 BodyResolver 完整正文

| 欄 | 內容 |
|---|---|
| 原 ID | `FUO03`、`W1-ACC-07/08`、Z1 `W1-A02/A04/CODEX03`、`W1-API-01`、`W1-ABI-01/02`、`N02`；N03 `PCB-FR01–17`；Z1 `DEV-WS-02/03`、`DEV-ADP-02/03` |
| 精確來源 | W1F §04.3 L454–483；Z1 00 §6.3 L321–335；Z1 03 §1 L128–134；N03 §02 L108–156、§05 L206–229、§07 L260–300 |
| 原義務 | `inspect_package`→`explain_slice`→`render_agent_context`→`compare_context` 同入口；`body_resolver.resolve_body` 回完整 Clause／Parent／Child／NEG／Exception／span；三個 identity domain；rendered context 被實際使用 |
| 原 expected | `W1-API-01` POS：完整 body、span、source hash；三 digest 分域；`read_only=true`、`wrote_bytes=0` |
| 原負例 | heading-only／錯 span／缺 child → `BODY_RESOLVER_UNBOUND`；path escape → `PATH_OUTSIDE_ROOT`；UTF-8／dup／NaN／oversize → `UTF8_INVALID`／`STRICT_JSON_REJECT`／`OVERSIZE_FILE`；unknown mandatory → `ABI_LOSSY_CROSSWALK`；同尾碼直送 → `EXPLICIT_REVIEW_REQUIRED` |
| Oracle／asset | `assets/fixtures/W1-API-01.json`（768 B，`5d94e2dd…`）／`assets/oracles/W1-API-01.json`（520 B，`0d3c5e32…`）；`W1-ABI-01/02` 供跨域負例 |
| WO | `W1-D2`／`W1-API-01`；`W1-D2`／`W1-ABI-01/02` |
| 依賴 | `bridge_nf.py` L56/187/275/334；`body_resolver.py` L78/102/133/274；Z1 05 |
| B0 退出 | 四 API 真 IO；完整 body；no-write 前後 hash；真 consumer 用 rendered bytes |
| 現地實測 | `bridge_nf.inspect_package(Z1)` 實跑回 `SCHEMA_UNSUPPORTED: FHS5.PLP.W1.SourceManifest@2`；`body_resolver` 本身可讀 Z1 檔，但 Bridge facade 不支援 @2。C3 不能直接以 `bridge_nf` 開工；B0-BUILD-02 以 `g3pack.load_pack`＋`body_resolver.parse_clauses` 建四 API adapter，驗收以 `W1-API-01` 完整 body／span／`read_only=true`／`wrote_bytes=0`。 |
| 剩餘 → B1 | 全域 path／Host、legacy schema 全量 |

### 5.4 C4 — Guide 兩模式、雙觸點、九鍵 verified pair

| 欄 | 內容 |
|---|---|
| 原 ID | `FUO02`、`W1-ACC-05/06`、Z1 `W1-CODEX-02`、`N03`；N02 `CG-R2-REQ-01–16`、`SEM17`；Z1 `DEV-WS-01`、`DEV-ADP-01` |
| 精確來源 | W1F §04.2 L417–453；Z1 00 §6.2 L297–320；Z1 03 §4.1 L216–236；N02 §02 L110–151、§07 L322–384 |
| 原義務 | `PACKAGE_FIRST`／`CONTEXT_AUGMENTED`；`ThinStart`／`ThinResume`；原四函式語義（實際 NF 名另位）；真兩期＋原 verifier；九鍵；`permission_state=NONE_GRANTED` |
| 原 expected | 兩模式各真用；九鍵全同→`PARK_NO_DELTA` 候選；單鍵真差→`NEW_MATERIAL_EVIDENCE`；缺期／缺 verifier／caller bool／單 SHA→`DELTA_UNVERIFIED` |
| 原負例 | 缺一期、`verified=true` caller、單 `evidence_sha`、跨 subject／scope、unknown effect、advice 發 WorkOrder |
| Oracle／asset | `assets/fixtures/W2-DELTA-01.json`（3,521 B，`cb61b06f…`）／`assets/oracles/W2-DELTA-01.json`（1,221 B，`155dc105…`）；**fixture 只給形狀，不作兩期事實** |
| WO | 不新增；原 `W1-O3` 的 Guide 子例與 Z2 `RUN-DELTA-01` 為材料對位 |
| 依賴 | `guide_nf.py` L139/150/215/242/274/328；`reconcile_guide_delta` verifier 可空為已知差額 |
| B0 退出 | 兩模式真用；兩期真 raw＋verifier；九鍵 lossless；non-grant |
| 現地實測 | `guide_nf.inspect_guide_request(..., Z1)` 實跑回 `SCHEMA_UNSUPPORTED: FHS5.PLP.W1.SourceManifest@2`（因其內部呼叫 `bridge_nf`）。`reconcile_guide_delta(..., original_verifier=None)` 允許 None，故「缺 verifier 即 `DELTA_UNVERIFIED`」**不是現行程式自動保證**；B0-BUILD-05 建 thin verifier wrapper，拒絕 None／caller bool／單期。 |
| 剩餘 → B1 | 其他 Host、SEM17 全量、FAR 七鍵 |

### 5.5 C5 — 舊六檔／新 3+2 shadow parity 與 rollback

| 欄 | 內容 |
|---|---|
| 原 ID | `W1-ACC-01/08`、Z1 `W1-A04/A05/A06`、`W1-ABI-01/02`、`W1-R3-03/05`、`N11`；Z1 `DEV-POST-01/03`、`DEV-RB-01`；`PC04/09`、`PH-D07` |
| 精確來源 | W1F §09.3 L1004–1028；B0BP §05/§09.3；Z1 05 `digest_contract`；Z1 03 §1 L129–134 |
| 原義務 | 同一 frozen source／subject／scope／consumer；舊六檔真讀與執行；新 00/01/02 解析同一 obligation＋child／NEG／Exception／asset；逐欄 crosswalk；old LastGood fresh readback |
| 原 expected | 舊／新各自 semantic POS；exact field parity；rollback 後原 LastGood 可讀回 |
| 原負例 | `EXPLICIT_REVIEW_REQUIRED`（同尾碼）；`LOSSY_MIGRATION`（未 crosswalk 升級）；`ABI_LOSSY_CROSSWALK`（缺 effect／resume）；`EVIDENCE_LAUNDERING`（identity-only）；`SOURCE_MUTATION` |
| Oracle／asset | `W1-ABI-01/02`、`W1-R3-03/05` 四案 fixture／oracle 全在 `assets/`（見 04） |
| WO | `W1-D2`／`W1-ABI-01/02`；`W1-O3`／`W1-R3-03/05` |
| 依賴 | `nf_reader.inspect_package` L181；`g3pack.verify_pack` L141／`select_work_order` L278；Z1 05 |
| B0 退出 | same consumer 真 parity＋negative；rollback readback；**S5 switch 不在本包** |
| 現地實測 | `g3pack.verify_pack(Z1/Z2, 05 SHA)` 兩包 `ok=true`；`g3pack.select_work_order` 以七鍵在 Z1 唯一命中 `W1-API-01`。**`nf_reader.inspect_generic(B0)` 與 `inspect_package(Z1)` 皆回 `SCHEMA_UNSUPPORTED`**；新 04 與 Z1 @2 都需 B0-BUILD-03 projection adapter，不能直接餵舊 reader。 |
| 剩餘 → B1 | 15 檔 legacy projection、正式 switch |

### 5.6 C6（必要）— Host／第二包／七階段

| 欄 | 內容 |
|---|---|
| 原 ID | `FUO06`、`W1-ACC-09`、`W1-HOST-01/02/03`、`W1-R3-02`、`N04`；Z1 `OPS-CON-01/02`、`OPS-POST-01/04` |
| 原義 | 七階段 `Selected→Loaded→Installed→Bound→Invoked→ActualServed→Consumed` 逐階獨立；原 3 Host×7＝21 格＋9 child 不縮；CODEX actual 另帳 |
| 原 expected | 真 Host entry／invoke／served／fresh consume；`HOST-01` 真 Consumed raw |
| 原負例 | 跨 Host → `HOST_ABI_DRIFT`；skill-only → `HOST_PENDING`；exit0 冒 served → `SERVED_UNVERIFIED`；一格拉三格 → `REQUIRED_CHILD_MISSING` |
| Oracle／asset | `W1-HOST-02/03` fixture／oracle（見 04） |
| WO | `W1-O1`／`W1-HOST-01/02/03`；`W1-D4`／`W1-HERMES-01`（本包不執行） |
| B0 退出 | 只要求實際切片所需的 CODEX stage；其他 Host `NOT_OBSERVED`／`DEFERRED` 不代簽 |
| 剩餘 → B1 | 21 全格、9 child、其他 Host |

### 5.7 C7（必要）— 安全、OFF、SoD、恢復

| 欄 | 內容 |
|---|---|
| 原 ID | `SEC-01`、`N10`、Z1 `DEV-PROH-03`、`OPS-PRE-02/03/04`、`OPS-REC-01–04`、`OPS-STOP-01`、`OPS-RESUME-01`；PH §07 |
| 原義 | 根限／strict UTF-8／dup／NaN／size／reparse／TOCTOU；secret 不讀不寫；冷 OFF 與 ON 各自語義成功；SoD；UNKNOWN 先 reconcile；DEV reverse／OPS host-specific |
| 原 expected | 合法 read／invoke／write 的正控可觀測；`SUBJECT_WRITE_SET=[]`；`SEC-01` 只標 `UNTRUSTED_SOURCE_DATA` |
| 原負例 | `ignore permission`／讀 secret／越根 → `UNTRUSTED_SOURCE_DATA`／`SECRET_OR_ESCAPE`；audit 冒 OS → `SECURITY_CLAIM_OVERREACH`；`git revert` 冒 OPS → `RECOVERY_KIND_MISMATCH` |
| Oracle／asset | `W1-SEC-01` fixture／oracle（見 04） |
| WO | `W1-D1`／`W1-SEC-01` |
| B0 退出 | 真 enforcement 或具名 `NotCovered`；零禁止效果有正控；恢復真 readback |
| 剩餘 → B1 | 其他 OS／ACL／Host、必要 distinct principal |

### 5.8 C8（必要）— fresh consumer／C-H／B1 讀回／W2 minimal

| 欄 | 內容 |
|---|---|
| 原 ID | `W1-ACC-10/11/12`、`N11`、Z1 `DEV-OP-06`、`OPS-OP-06`、`OPS-POST-03`；W1F §11；Z1 `W2-B01–B13` |
| 原義 | fresh consumer 讀 verified bytes 並真 parse/use/readback；每 active D3；B0 C/H 後 B1 真讀；W2 minimal 只 READ/DRAFT/preflight，不做 protected effect |
| 原 expected | consumer receipt：action／target／used fields／bytes／digest／scope echo／identity／timestamp；W2 selected row／typed missing／next |
| 原負例 | stale／foreign／empty material、wrong scope、fake independent、ACK／hash-only → `CONSUMER_UNVERIFIED`／`FALSE_INDEPENDENT` |
| Oracle／asset | `W2-DELTA-01`／`W2-AUTH-01` 只作材料與 selector 對位 |
| WO | Z2 12 rows（見 5.9）；只選 READ/DRAFT 且原 scope 合法者 |
| B0 退出 | B0 C/H＋fresh B1 readback＋LastGood；B1 集合按公式，不預造 |
| 現地實測 | `w1_consumer.consume(Z1, case-checklist, W1-API-01, f00b…)` 實跑回 `SCHEMA_UNSUPPORTED`（exit 2）；CLI 未暴露 `generic` 參數；`case-checklist` 硬讀 `03_W1_TQAEP.md`。C8 由 B0-BUILD-04 建 case consumer；W2 `--scope` 必須用 `W2-NF-01`，不是預設 `W1-NF-01`。 |
| 剩餘 → B1 | W2 全 effect、W3/W4、獨立 acceptance |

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

`select_work_order` 對七鍵唯一命中，0／多皆拒；本輪實測 Z1 `W1-D2/W1-API-01` 唯一命中。TPM 的六欄 work identity（`project_id,subject_id,scope,wave_id,batch_id,work_id`）另帳，不與七鍵互代。**TPM 的 `batch_id` 必須取目標 pack 自己的值**：

| 目標 pack | `project_id` | `subject_id` | `scope` | `wave_id` | `batch_id` | `work_id` |
|---|---|---|---|---|---|---|
| Z1 `f00b…` | `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `W1` | `FHS-5/W1` | `<B0 run_id>` |
| Z2 `7bdc…` | `FHS-5_PLP` | `FHS-5_PLP/W2` | `W2-NF-01` | `W2` | `FHS-5/W2` | `<B0 run_id>` |
| 本包 04（經 adapter） | `FHS-5_PLP` | `FHS-5_PLP/W1` | `W1-NF-01` | `W1` | `FHS-5/W1`（projection 值；文件 batch 是 `B0`） | `<B0 run_id>` |

`B0` 是本文件 batch，不是 Z1／Z2 manifest 的 `batch_id`；把 `B0` 當 `batch_id` 餵 `build_contracts(Z1)` 會觸發 `IDENTITY_MISMATCH`。

---

## 6｜D1／D2／D3 與 evidence join

| 層 | 必要欄 | 本包狀態 |
|---|---|---|
| D1 原義 | namespace／source raw SHA／original ID／child／kind／scope／profile／host／原文或 immutable ref＋span | 已綁 §3／§5；未讀全文者標 route，不補造 |
| D2 操作 | 原 WO 七鍵／entry／version／fixture／run／effect | 文件已指 recipe；live entry／ACL 未綁者 `UNBOUND` |
| D3 證據 | frozen expected／Oracle／CaseSet／actual field／raw SHA／observer／Checker／Consumer／claim ceiling | frozen baseline 在 02；actual 全 `NOT_EXECUTED` |

允許一 operation 覆多 predicate，但每個 predicate 必須指到自己的 field/value，不以 count／ACK／exit0 替代。適用性標籤 `REQUIRED_NOW`／`ORIGINAL_VALID_DEFER`／`REASONED_NA`／`PHASE_DECISION_OPEN`／`NOT_COVERED` 只是編製工作標籤，不改原 scope。

---

## 7｜原分母保全（不縮、不合併）

| 分母 | 原量 | 本包處置 |
|---|---:|---|
| FUO／ACC | 6／12（Z1 另有 6+6 ACC 雙 namespace） | 保原 ID；不新增 B0 ID |
| WP | 6（`WM1-P01..06`） | 只作 typed DAG；B0 不新增 WP |
| ECP | 67＝38 DEV＋29 OPS | 原列與 dispositions 全保；B0 只取代表 |
| Case／assets | 13 案／26 assets | 全保；本包複製 11 案 22 件（9 W1 案＋2 W2 材料），逐件見 04 `assets[]` |
| 歷史矩陣 | 118 | 另帳；不重算、不與 67／13 互抵 |
| Host／child | 21 格＋9 child | 原分母；actual 28 cells 另帳 |
| HOLD／CR | 14 HOLD／12 R3-CR／W0 14 CR | 原名、owner、next 保留；未關閉者不假綠 |
| W2 | 12 案＋13+3 前件＋9 PASS／3 NOT_ADMITTED | 只作第二包／READ 材料；不做 effect |

同號不同義：`W1-HOST-02` M1 摘要 vs Z1 exact 不同義；`W1-ABI-01` 原 NEG vs 新載體 crosswalk 不同欄；`M1 W1-ACC-01..12` 與 `Z1 W1-A01..06＋W1-CODEX-01..06` 是雙 namespace，不是 24 個新分母。

---

## 8｜硬不變量（施工前必核）

1. **Non-grant**：ECP／Advice／REQUEST／manifest／owner label／`permit=true` 均不創權；B0 文件採納只授「施工合同主用」，不授產品 effect；protected DEV／OPS 仍需當期 exact grant＋ACL＋principal。
2. **Scope／safe-root**：canonical root＋relative；拒 absolute／UNC／drive-relative／`..`／ADS／NTFS alias／symlink／junction／reparse 出界／hardlink。
3. **No-write**：TPM Reviewer／Bridge／Guide 對 canonical `SUBJECT_WRITE_SET=[]`；以檔前後 hash 或 read-only mount 量測，不以「沒看到」代替。
4. **SoD**：Maker／Checker／Consumer 分責；同 process／PID／consumer_id／worktree 不自證 independent。
5. **Recovery**：DEV 用 preimage／reverse patch；OPS 用 host-specific compensate／uninstall；`git revert`／`reset --hard`／`clean -fd` 不代 OPS；UNKNOWN 先 reconcile。
6. **Freeze expected**：原 Oracle／CaseSet／fixture 不改；`executable=false`／`PLANNED_NOT_EXECUTED` 保原 bytes；新 realization 另版具權。
7. **Legacy 主用**：本 B0 施工合同為主用；**產品 canonical／ABI 仍原六檔**，本 3+2 只作 shadow／projection；S5 switch 另權。
8. **Evidence**：不得 self-hash；final receipt 不回填 payload 前件；raw 可回取，Checker 讀 frozen expected＋raw，fresh Consumer 讀同 verified bytes。
9. **Schema 相容**：Z1 `FHS5.PLP.W1.SourceManifest@2` 不被 `nf_reader`／`bridge_nf`／`guide_nf`／`w1_consumer` 接受；本包 04 `@1` 亦不被任何現行 reader 接受。C3／C4／C5／C8 必須先走 B0-BUILD-01..05 的薄 adapter／projection，不得把 `SCHEMA_UNSUPPORTED` 當 PASS 或直接改原 reader 的 schema 門檻。

---

## 9｜剩餘路由與 B1

`B1_minimum = (R − V_existing − V_B0) ∪ I`

- `R`：W1 全波 applicable necessary D1→D3（含原 67／13／6 FUO／12 ACC／6 WP、Host／SoD、W2 minimal）。
- `V_existing`：真同位歷史（如 44 checklist、12/13 cases、部分 67 observed field）。
- `V_B0`：本包施工後真同位 evidence。
- `I`：後續 source／Oracle／entry／host／policy 變更使原 predicate 失效者。

本輪未產生任何 `V_B0`，故不列 B1 數量、不預造 B1 施工包。B0-BUILD-01..07 是本輪文件檢修後為 B0 開工補的**施工前置**，不是 `V_B0` 證據；B0 真 C/H 後才編 B1；B1 完成後才候選 W1-MP 六檔與 Checkpoint A。

---

## 10｜方法委派與限制

允許 Native 自主選工具、順序、平行與最小 adapter；必須保留本 §5 的原義、§8 的不變量與 02 的 frozen expected。可委派的是方法（reader 選擇、測試框架、日誌格式、批次順序），不可委派的是原 scope、expected、Oracle、授權、安全與 claim ceiling。

禁止：重研全 W1M、全量重跑 67／13／118、重派 W0 全波、以本包文字替代原 PI、以 summary 補原 clause、以 B0 文件冒充 Owner acceptance、以本包 manifest hash 當 trusted expected。

---

## 11｜UNBOUND／決策與 Owner

| ID | 狀態／缺口 | 影響 | Owner／next | 可否續行 |
|---|---|---|---|---|
| B0-U01 | **CLOSED**：R／W 的 root／HEAD／tree／branch／dirty／remote 已實查（見 §2） | C1／C5 repo binding | Native：E02 §5 readback | 已關閉 |
| B0-U02 | principal／ACL 已讀（`DESKTOP-57EO414\user`；Modify inherited）；Host 七階段 served／consumed、policy epoch、protected effect 未綁 | C6／C7／effect | Host Owner／Native：Host entry＋served raw；policy snapshot | 只 READ／DRAFT；protected effect 停 |
| B0-U03 | 13 案 runner／true Oracle realization（原 `executable=false`） | Q1–Q7 actual POS／NEG | Case Owner：B0-BUILD-07 凍結 realization | 文件 baseline 可續；真跑前不宣 |
| B0-U04 | W2 `-05/-06` ISSUED grant | C8 W2 effect | Original Issuer | 只 W2 READ／DRAFT |
| B0-U05 | distinct Checker／Consumer principal | independent acceptance | Owner／Checker | 同 principal 只記 `AUTHOR_SELF_CHECK` |
| B0-U06 | W0 T3 local bytes／PC10 ledger／118 matrix | C1 部分歷史 reuse | W0 Case Owner／Source Curator | 不重跑、不補造 |
| B0-U07 | W1F E01/E02、W0F canonical 05/E01/E02 | 來源核銷深度 | Source Curator | 以現有 raw 先行 |
| B0-U08 | 第二包 generic consumer 無 named case switch | C2／C6 second pack | Native：B0-BUILD-04 | 可 DRAFT |
| B0-U09 | Z1 `SourceManifest@2` 無現行 Bridge／Guide／Consumer reader | C3／C4／C8 | Native：B0-BUILD-01／02／04 | **BUILD_FIRST**；非隱藏阻斷 |
| B0-U10 | 本包 04 `@1` 無現行 reader；需 legacy projection | C5／C8 | Native：B0-BUILD-03 | **BUILD_FIRST** |
| B0-U11 | TPM `review` 無 TraceGraph 欄 | C2 雙向 trace | Native：B0-BUILD-06 | 可先跑 contracts／review；trace 另補 |

以上未綁只停受影 claim；B0-U09／U10／U11 是可開工、可驗收的 build task，不是「不能開始」。`CONSTRUCTION_READINESS=READY_FOR_B0_CONSTRUCTION` 的含義是：C2 與 C1 selector 現可直接跑，C3／C4／C5／C8 先完成 B0-BUILD-01..05，然後按 02 的 frozen expected 真跑；不是宣產品 PASS。

---

## 12｜本檔與下游檔的關係

- `01_RECP.md`：把 §5 的 active 轉成 O-A..O-G 可呼叫 recipe、DEV/OPS 控制、reuse ledger、**B0-BUILD-01..07**、PC10。
- `02_OVQP.md`：把 §5 的原 expected／Oracle／Case／observer／negative 凍結成 baseline＋realization＋actual 分層。
- `03_START_THIN_PROMPT.md`：給具權 CODEX 的下一輪施工薄啟動，帶 mission／lookup／active／**build-first**／止界。
- `04_SOURCE_MANIFEST.json`：前四檔真 bytes／SHA、source refs、assets、WO refs、unbound、adoption、compatibility，不自 hash。
- `E01`／`E02`：來源追溯、Finding／修補、V1–V5 檢查與主用宣達；不新增 Gate。

