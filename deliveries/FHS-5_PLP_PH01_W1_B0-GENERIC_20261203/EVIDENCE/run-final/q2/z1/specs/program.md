# Program SPEC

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

<!-- source: 00_W1_PI_PD.md:407-421 sha256=c10e35297cf6e0116784fc9d875345d8b50430438a66f68ed9d4ee3100ed48ae -->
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

<!-- source: 00_W1_PI_PD.md:422-437 sha256=b6d6efe5e53f5371a522702c73549502a682165dc58d438a5fc4d9131d309c2f -->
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
