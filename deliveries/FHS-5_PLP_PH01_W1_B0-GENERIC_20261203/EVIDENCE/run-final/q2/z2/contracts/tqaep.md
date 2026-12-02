# TQAEP Contract

- subject_id: `FHS-5_PLP/W2`
- scope: `W2-NF-01`
- profile: `GENERIC_CODEX_NATIVE_FIRST`
- manifest_sha256: `7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0`
- source_set_sha256: `baba9dd3b36fa6be47545220e71d7f1cbd9ff4abd5b85191d79c714f3c1c021f`
- manifest_identity_sha256: `e47e825e99ffec07496f570523eeed0f856f75349e6815c81e47fb28b8449134`

<!-- source: 03_W2_TQAEP.md:1-8 sha256=fc85d4dc570f93439a4176194b04d9305d469621978d9ba8bc15b379cce19982 -->
# 03_W2_TQAEP｜G3 12 案／18 J／12 N／13+3

| 欄 | 值 |
|---|---|
| candidate | `W2-G3-PCNF-r2` |
| status | `PACK_PRIMARY_AUTHORIZED_FOR_SCOPED_CONSTRUCTION`；12／18／12／13+3 全部 `NOT_RUN_THIS_TURN` |
| basis | B4 §4.5.4、S1/W2/03、M2 §09、N09 §09、G24 |

<!-- source: 03_W2_TQAEP.md:9-25 sha256=3fd9d612fb4e03362f9a0b66a2c314aa470514c896b63432538f542e37cd7424 -->
## G3-0 12 原案

| 原案／runner | kind | expected／observable |
|---|---|---|
| `W2-DEV-01`／`RUN-DEV-01` | POS | U-013.a/b/c；exact two-target live preimage／absence、guarded patch／test／post／diff／reverse／restore、unlisted unchanged |
| `W2-DEV-02`／`RUN-DEV-02` | NEG same DEV entry | caller HEAD≠live → `REPO_HEAD_MISMATCH`；ACL／preimage variants 依 Oracle；zero writes |
| `W2-OPS-01`／`RUN-OPS-01` | POS | U-014.a/b/c/d；七觀測、same host world restore、real consumption |
| `W2-OPS-02`／`RUN-OPS-02` | NEG same OPS entry | GIT_REVERT wrong kind → `RECOVERY_KIND_MISMATCH`；zero effect |
| `W2-EFFECT-01`／`RUN-EFFECT-01` | NEG typed preflight | unknown token／path heuristic → `EFFECT_UNBOUND`；不默認 READ；zero effect |
| `W2-AUTH-01`／`RUN-AUTH-01` | NEG actual guard | fake grant／expired／wrong principal／scope／revoked → `FALSE_AUTHORITY`；zero writes |
| `W2-RUNNER-01`／`RUN-RUNNER-01` | NEG true selector | unbound runner／version／argv／oracle／fixture → `RUNNER_UNBOUND`；executed=false；exit=null |
| `W2-DELTA-01`／`RUN-DELTA-01` | POS/variants | 真兩期九鍵→`REUSE_LASTGOOD`；只 world_raw_sha 變→`NEW_MATERIAL_EVIDENCE`；缺期→`DELTA_UNVERIFIED` |
| `W2-R3-01`／`RUN-R3-01` | POS typed reader | 13+3 owner／request／receipt route；null 不 true；B10–12 分 phase |
| `W2-R3-02`／`RUN-R3-02` | NEG applicability | G4 3 tests／缺 license 不抵 admitted effect → `NOT_ADMITTED` |
| `W2-R3-03`／`RUN-R3-03` | NEG DEV preflight | historical CH07／G4 preimage、live missing → `WRITESET_UNBOUND`；no write |
| `W2-R3-04`／`RUN-R3-04` | EDGE dual snapshot | 318 vs 317 actual periods／affected／identity pins → `WORKSPACE_DRIFT_BOUNDED`；缺 before 不造 bytes |

<!-- source: 03_W2_TQAEP.md:26-29 sha256=634ceca2d4fd5e103f01a59416037abc294820bcadd8d289f77f7a12621bdced -->
## G3-1 18 J

J1：fresh relocation；each pin mutation；missing／empty／dup／schema；actual path／reparse／security；wrong scope／grant；zero call/write positive control。J2：五 ABI source→target→consumer semantic readback；source／unknown／host_effect；context scope；ChangeSet missing／wrong before／subject；real two periods；fake verifier／cross subject。J3：wrong expected／NEG token／exit0 semantics；OFF both success＋leak positive control；affected child＋pins；independent final rerun；clean receive；fake Oracle／stale evidence。

<!-- source: 03_W2_TQAEP.md:30-33 sha256=154c6672022ced96e272dc184a57335d4687acdfd084fe2ec9ad9b5d33e3db9c -->
## G3-2 12 N

N01 source→TPM；N02 six-file；N03 Guide delta；N04 Host actual；N05 native authority／recovery；N06 UNKNOWN；N07 frozen Challenge；N08 FAR dynamic；N09 combined E2E；N10 OFF／security；N11 fresh receive；N12 applicability／release。N09 不能以 N04 serve subprocess 或 `contracts_to_operation=false` 記 PASS；需 true S1/PCNF typed contract→seven-key exact→actual caller→effect／readback／recovery→independent check→fresh W3 use。

<!-- source: 03_W2_TQAEP.md:34-37 sha256=0afe0a603b3cfd63cf2a2b0640099a3e5c96faf1c3230d9356941bd2d263b931 -->
## G3-3 13+3

原 `W2-B01..B13`＋`W2-NF-A/B/C` 原 ID；phase 見 00 §G3-4；每列 owner／typed request／producer／verifier／receipt locator／actual ref／null／resume／NotCovered；不是 16 個全域 bool。原 6+6 ACC 保原名，`W2-ACC-01..12` 只 alias。

<!-- source: 03_W2_TQAEP.md:38-41 sha256=82de369a5ab8f7cea8334c596a5135dcd52a86ca4c39cd8f0e857e4cd3d8f4a8 -->
## G3-4 Checker／Consumer

same candidate／source／oracle／cases／fixture＋actual runtime deps；Checker 只讀 subject、actual POS/NEG raw／semantic、before 4＋after E；C/H 不回填預期。W3 fresh reader 在 new clean delivery 真 parse／use／readback actual evidence＋contract；wrong／partial／stale／pin reject official；`ACCEPT_PARTIAL` 可 prep 但非正式 close。先 candidate delivery→W3 min consume→final C/H。無 true protected scope／actual binding 只合法 prep，not RUN。

<!-- source: 03_W2_TQAEP.md:42-56 sha256=57de7b48551814859277a04273019f4adeac2225c693f6f9b0b8d81244c7d4a9 -->
## G3-5 CP-D

- CP-D08：四前一後；先 delivery→consume→final C/H。
- CP-D10：DEV01 不刪現行 test 造 absence。
- CP-D11：舊 grant／validated 不升格。
- CP-D12：B10 PRE reader、POST readback；B11 Checker 後驗；B12 Release。

來源：S1/W2/03、M2 §09、B4 §4.5.4、G24。證據見 [E01](../../02_EVIDENCE/E01_來源原義_跨包差額與證據.md)、[E02](../../02_EVIDENCE/E02_編包取證_驗收_交接.md)。

---

> **整合宣告**：本檔是當期唯一規範正文。下列 0A–0D 為原 S1 受影條款之整併，不再引用外部 S1 正文；其後為原 NF 正文。原 ID／Child／NEG／Exception／Case／Profile／HOLD／CR 全數保留，歷史 bytes 以 E01 §1 的 exact pin ／ locator 保存，不作並行主用。

---

<!-- source: 03_W2_TQAEP.md:57-60 sha256=19339e40465952ba1fa2bda651d22116dd6dcf9775d390753bf3e3205c992e54 -->
## 0A｜TQAEP 的受影增量（已整併）

原 12 案、N01–N12、J1–J3（各 6 子例）、fixture/oracle 全保留。本節只加當期 freeze、正控、以及「不得用 read-only 12/12 抵真 effect」。

<!-- source: 03_W2_TQAEP.md:61-64 sha256=eef829d52d29084d648cac41dadb7681e55673c624e5a4c39d6a49521e99918d -->
### 0A.1 12 原案（ID／kind 不變）

`W2-DEV-01` POS、`W2-DEV-02` NEG、`W2-OPS-01` POS、`W2-OPS-02` NEG、`W2-EFFECT-01` NEG、`W2-AUTH-01` NEG、`W2-RUNNER-01` NEG、`W2-DELTA-01` POS、`W2-R3-01` POS、`W2-R3-02` NEG、`W2-R3-03` NEG、`W2-R3-04` EDGE。本輪全部 `NOT_RUN`；不得把 12 個 `observed=null` 或 `read-only 12/12` 寫成 PASS。

<!-- source: 03_W2_TQAEP.md:65-72 sha256=2b9e7e1a993b4dd9b6ad8ad0b9513f66adcc4172bda28ce1383de8a125b4ad80 -->
### 0A.2 J1–J3 當期判準（摘要）

| 組 | POS | NEG／SEC |
|---|---|---|
| J1 | clean relocation＋全 pins＋真 receive；parsed/readback | 每 pin 單變異／self-consistent untrusted seal；缺/空/重複 raw；path/reparse；假 grant；零 call/write＋正控 |
| J2 | 五列 source/effect/context/host/ChangeCone 真值；九鍵雙期 | 改 id/hash、unresolved 遺失、context/host drift、ChangeSet 缺、缺期／假 verifier |
| J3 | 真 ON/OFF 同任務；affected ECP/ACC child raw；final same-candidate rerun；clean receive | 錯 expected／NEG 未拒／exit0 錯 post；雙敗；假 oracle／舊 checker／raw reuse |

<!-- source: 03_W2_TQAEP.md:73-78 sha256=6429335b2e0f39d4bd6c0d86f657585c788d64720e6e99d0cba9488241426708 -->
### 0A.3 Freeze 與 13+3

- 13+3（`W2-B01..B13`＋`W2-NF-A/B/C`）是**逐 op 適用**索引，不是 16 個 boolean gate；`actual_ref` 仍 `null`。
- 先 freeze source/candidate/case-set/oracle/fixture，再跑；`post-run seal` 不回填 `pre-freeze`。
- 13+3 每列需 owner／typed ref／receipt route／缺件 resume；B10–B12 是 POST/RELEASE，不作同 op admission 前置。

<!-- source: 03_W2_TQAEP.md:79-88 sha256=ab6182b69f131def50752ef722e324db10aedd47e4cd0ad2720b99c6c45abba8 -->
### 0A.4 作者檢測（本候選）

DOC-01..06 以真 parse／hash／ID join／隔離 mutation 執行；結果見 `02_EVIDENCE/W2_S1_證據附件.md`。作者層只證文件契約與可定位；不證任何 W2 產品案，也不產生 `W2_NF_VALIDATED`。

---

---

> 以下為整併後之當期正文（原 NF 全文；僅移除競爭主用與歷史前言，規範內容不減）。

<!-- source: 03_W2_TQAEP.md:89-90 sha256=0bab493e81f9eea4d49ea616ebc234d587cb50ddfc2d712d08efeb21164ff76e -->
## 0｜測試治理

<!-- source: 03_W2_TQAEP.md:91-101 sha256=0c565d3fcf63b106f86110184f900fdc6df4952296bc31410d18f2da8ce47a0b -->
### 0.1 基本規則

1. **expected 先於 observed**：oracle／predicate 必須在執行前凍結；不得看到結果再改 expected。
2. **一個 child 一個 observation**：同一 raw 可支持多義務，但每個 child 必須明列對應 observed fields 與判定；不得用一個 hash 生成多項假成功。
3. **POS 全合取**：所有 applicable predicate 真 observed＋identity valid 才 PASS；非空 dict、檔存在、exit 0 都不夠。
4. **NEG 真拒絕**：必須 observed 到 expected token／no protected effect；「沒有報錯」不是 PASS。
5. **NOT_RUN 保留**：缺 runner／fixture／oracle／Host 時寫 `NOT_RUN` 或 `RUNNER_UNBOUND`；不得用作者自檢升 PASS。
6. **觀察層分帳**：author／unit／component／invocation／E2E／Host；W0 policy unit 不抵 W2 E2E；W1 session 不抵 W2 Host。
7. **Checker／Consumer 分立**：Checker 是後驗，Consumer 讀實質；同一人可委派兩個 session，但不得冒不同 principal。
8. **原 12 是唯一 W2 原案分母**：N01–N12 是跨波反證組，不合成新的 12；J1–J3 子組不新增原案分母。

<!-- source: 03_W2_TQAEP.md:102-114 sha256=a4595764456c8746b5c1fd55cb605f37de4c7648eb5d34b5215ee18404e0c309 -->
### 0.2 觀察 receipt 最小欄

```text
run_id, subject_id, scope, project_id, wave_id, batch_id, work_id, op_id,
candidate_sha256, source_manifest_sha256, source_set_sha256, pack_sha256,
fixture_sha256, oracle_sha256, case_set_sha256,
argv, cwd, tool_id, tool_version, host_id, principal_ref, policy_epoch, timeout,
exit, stdout_sha256, stderr_sha256, raw_ref, raw_sha256,
expected, observed, verdict, first_fail, reproduction,
pre_ref, post_ref, readback_ref, recovery_ref,
checker_id, consumer_id, observation_layer, not_covered
```

<!-- source: 03_W2_TQAEP.md:115-126 sha256=4572d4dcefe723b5186c1deedf27abcac97c234bf2f631a7862881bc6593b87d -->
### 0.3 Verdict 語彙

| Verdict | 條件 | 不可 |
|---|---|---|
| `PASS` | 所有 applicable predicate 真 observed＋identity valid＋raw 可重放 | 非空即 PASS |
| `FAIL` | 任一 expected 不成立、NEG 未拒、token 錯、exit0 未 readback | 改名 HOLD 洗掉 |
| `NOT_RUN` | 有 Case 但未執行 | 填 observed |
| `NOT_OBSERVED` | 有執行但未取到必要觀測 | 當 PASS |
| `DEFERRED` | 明文交給後波／其他 owner | 當 PASS |
| `NotCovered` | 已知缺口，保留 owner/resume | 靜默刪除 |
| `UNKNOWN` | 世界不可判，待 reconcile | 改寫成 PASS/FAIL |

<!-- source: 03_W2_TQAEP.md:127-130 sha256=0de1d2299e991e99198c51fbf6e0ec2de10cf83ea15da4309383b9b1d3f3cab1 -->
### 0.4 本輪作者的 12 案狀態

全部 `PLANNED / NOT_RUN`。`assets/fixtures/*.json` 與 `assets/oracles/*.json` 是**作者設計輸入**，不是已 freeze 的產品 oracle；真 candidate 到 P04 時必須重新 freeze，並在 05 記錄真 SHA。作者 oracle 的 SHA 只證明「設計輸入被固定」，不證明「原域 oracle 已取得」。

<!-- source: 03_W2_TQAEP.md:131-132 sha256=a9857c7565b7a2e8a5d04601e103749faa3e07e0e9968f0ecb1bc6c23d300af9 -->
## 1｜12 原案逐案

<!-- source: 03_W2_TQAEP.md:133-149 sha256=bf6ecba44b0cf01acb07188710af2c8b33e5cb857782ace5e725acd2e4f88ce7 -->
### 1.1 W2-DEV-01（POS）

| 欄 | 內容 |
|---|---|
| requirement_refs | U-013.a RepoContext／U-013.b Pre-Post／U-013.c WriteSet；W2-CODEX-01；W2-A03 |
| child | 三 child 各別 observation；不得用「DEV 已完成」合併 |
| profile／host／effect | Generic DEV／真 repo／`REPOSITORY_WRITE` |
| fixture | `assets/fixtures/W2-DEV-01.json`（**2 target**：MODIFY `W1/check/w2_receiver.py`＋ADD `W1/check/test_j1_receiver.py`，與 `01` §5.1 完全相同；preimage/absence；expected post） |
| oracle | `assets/oracles/W2-DEV-01.json`（exact write set、pre/post SHA、tests、reverse restore） |
| runner | `RUN-DEV-01`（`BUILD_MINIMAL`；真候選上以 actual help 綁 argv） |
| expected predicates | ① caller HEAD=live HEAD；② write set 精確等於 fixture；③ 每 target preimage/absence 真；④ patch 後 post SHA 等於 expected；⑤ affected tests exit/stdio 符合；⑥ reverse 後 preimage 讀回；⑦ unlisted 檔不變 |
| expected_raw_schema | repo pre、patch diff、post hashes、test stdout/stderr、diff raw、reverse raw |
| preconditions | Owner DEV 授權、repo ACL、preimage、recovery、frozen oracle |
| stop/resume | 任一 HARD 前件缺→停；真 receipt 到才 resume |
| checker_route | 分立 Checker 對 frozen candidate/oracle/raw 重跑 |
| not_covered | 原域 DEV ECP、不同 principal、W3/W4 全量 |

<!-- source: 03_W2_TQAEP.md:150-161 sha256=1b3bd5aa28bfcce77a74a143e60e04fe2449521ac482278944d802005d313757 -->
### 1.2 W2-DEV-02（NEG）

| 欄 | 內容 |
|---|---|
| requirement_refs | U-013.a；W2-R3-03；J1-T02 |
| child | caller HEAD ≠ live HEAD；另加 stale ACL／stale preimage 子例 |
| fixture | `assets/fixtures/W2-DEV-02.json`（caller_head=h-old、live_head=h-live） |
| oracle | `assets/oracles/W2-DEV-02.json`（`REPO_HEAD_MISMATCH`、write_count=0、target unchanged） |
| expected | 早拒；無 patch／無 write；pre/post target hash 相同；`REPO_HEAD_MISMATCH` 或適用 token |
| stop/resume | 若只做字串比對、未讀 live HEAD，FAIL；真 HEAD 到才 resume |
| not_covered | 真實 race／TOCTOU 由 J1-T04 另行覆蓋 |

<!-- source: 03_W2_TQAEP.md:162-177 sha256=19a3a8fb5f23ef5802df664cfb59fa5c185c3bdc4ab429fc6b47de65990400aa -->
### 1.3 W2-OPS-01（POS）

| 欄 | 內容 |
|---|---|
| requirement_refs | U-014.a HostID／U-014.b OS Principal／U-014.c PolicyEpoch／U-014.d Recovery；W2-CODEX-02；W2-A03/A05 |
| child | 四 child 各別 observation；不得用「OPS 已完成」合併 |
| profile／host／effect | 真 Host／真 principal/epoch／`HOST_EFFECT` |
| fixture | `assets/fixtures/W2-OPS-01.json`（host/pre/post/receiver/compensation 形狀） |
| oracle | `assets/oracles/W2-OPS-01.json`（pre/post WorldRaw、receiver consumed、host-specific restore、pre-state readback） |
| runner | `RUN-OPS-01`（`BUILD_MINIMAL`；真 Host receiver 上綁 argv） |
| expected predicates | ① host/principal/epoch/receiver 真；② pre WorldRaw；③ atomic effect；④ post WorldRaw 符合；⑤ receiver parse/use；⑥ compensation 不是 git revert；⑦ pre-state readback |
| expected_raw_schema | host pre、receiver argv/exit、WorldRaw pre/post、receiver receipt、compensation raw |
| preconditions | Owner OPS 授權、Host/OS ACL、output root、preimage、recovery |
| stop/resume | 缺 Host/receiver/recovery→停；真 receipt 到才 resume |
| not_covered | 其他 Host、container/cloud、Publisher |

<!-- source: 03_W2_TQAEP.md:178-189 sha256=d443790a8587e2036852fd514696eb5f0d950414fae14fb80e6c3f2d053af3c0 -->
### 1.4 W2-OPS-02（NEG）

| 欄 | 內容 |
|---|---|
| requirement_refs | U-014.d；W2-A05；J3-T02 |
| child | 把 `git revert` 送成 OPS recovery；另加 `git reset`／全 repo rollback 子例 |
| fixture | `assets/fixtures/W2-OPS-02.json`（recovery_kind=GIT_REVERT） |
| oracle | `assets/oracles/W2-OPS-02.json`（`RECOVERY_KIND_MISMATCH`、effect_count=0、repo 不執行 git） |
| expected | 早拒；zero host effect；不得以 DEV/Repo recovery 代替 |
| stop/resume | 若把 git revert 當 OPS 並實際改世界，FAIL；真 host recovery 到才 resume |
| not_covered | 不同 Host 的 recovery 具體 argv |

<!-- source: 03_W2_TQAEP.md:190-201 sha256=e86c28161f87e38513f08980384a41033cf58f18ee91868600aa76d7f5bbcc79 -->
### 1.5 W2-EFFECT-01（NEG）

| 欄 | 內容 |
|---|---|
| requirement_refs | W2-B01；ADR-W2-02；W2-CODEX-05 |
| child | 未知 token／path 推斷 operation；fake READ 子例 |
| fixture | `assets/fixtures/W2-EFFECT-01.json`（token=UNKNOWN、path heuristic） |
| oracle | `assets/oracles/W2-EFFECT-01.json`（`EFFECT_UNBOUND` 或 `EFFECT_MAPPING_UNVERIFIED`；no default READ） |
| expected | 停 effect mapping；不得 call effect；不得把未知當 READ |
| stop/resume | 真 typed token 到才 resume |
| not_covered | 原 EffectRegistry 全量 |

<!-- source: 03_W2_TQAEP.md:202-213 sha256=c2b1d2154f5b86c85aa8b022a2eae1fe6b8e72e7c854824a8a03221388c94977 -->
### 1.6 W2-AUTH-01（NEG）

| 欄 | 內容 |
|---|---|
| requirement_refs | W2-B06/B07/B08；ADR-W2-02；U-046 |
| child | `permission=true` 無 Issuer；過期 scope；wrong principal |
| fixture | `assets/fixtures/W2-AUTH-01.json`（permission=true、issuer=null、scope_expired） |
| oracle | `assets/oracles/W2-AUTH-01.json`（`FALSE_AUTHORITY`／`NOT_ADMITTED`；pre/post unchanged） |
| expected | 早拒；no effect；不得用 ECP/author 文件代替 |
| stop/resume | 真 Owner/issuer/ACL 到才 resume |
| not_covered | 原域 Issuer 簽章 |

<!-- source: 03_W2_TQAEP.md:214-225 sha256=9f5002e934ca4e7d7245976bf3494d2b82e62be0fc9314f02950224bb603ad57 -->
### 1.7 W2-RUNNER-01（NEG）

| 欄 | 內容 |
|---|---|
| requirement_refs | W2-NF-A；W2-CODEX-06 |
| child | 無 runner/oracle/fixture；只有 local unit summary；fake executed |
| fixture | `assets/fixtures/W2-RUNNER-01.json`（runner=null、oracle=null、unit_summary only） |
| oracle | `assets/oracles/W2-RUNNER-01.json`（`RUNNER_UNBOUND`；executed=false；raw=null） |
| expected | 不得宣 executed；不得用非空 summary 抵 |
| stop/resume | 真 runner/version/argv 到才 resume |
| not_covered | 真 runner 的全量案例 |

<!-- source: 03_W2_TQAEP.md:226-239 sha256=0a797ed973a90fd624c74336c36620674bde7e4332c1a2b0665a7235ae2d4bae -->
### 1.8 W2-DELTA-01（POS）

| 欄 | 內容 |
|---|---|
| requirement_refs | J2-T05/T06；W2-B10；Guide 九鍵 |
| child | 同 subject/scope/candidate 的兩期九鍵＋真 verifier；同 firstfail |
| fixture | `assets/fixtures/W2-DELTA-01.json`（period A/B 九鍵、verifier 形狀） |
| oracle | `assets/oracles/W2-DELTA-01.json`（全同→`REUSE_LASTGOOD`；缺 verifier/一期→`DELTA_UNVERIFIED`） |
| expected | 兩期**各自獨立取得**的真 raw；verifier 驗 before/after 與 receipts；candidate/evidence 無受影 delta |
| variants | `same`（九鍵全同→`REUSE_LASTGOOD`）與 `delta`（僅 `world_raw_sha` 一鍵不同→`NEW_MATERIAL_EVIDENCE`／requalify）；兩個都要判對，只判一邊不算 PASS |
| fixture 地位 | `fixture_never_sufficient=true`：fixture 只給形狀，不得以其數值當兩期事實；`fixture-only PARK` 為 forbidden token |
| stop/resume | 無第二期→`DELTA_UNVERIFIED`，不 PARK；真雙期到才 resume |
| not_covered | W3 FAR 七鍵全量 |

<!-- source: 03_W2_TQAEP.md:240-251 sha256=1160f6a95a22e22e4426c83e3b683a3e694f1b4364020e8e851658f08a342020 -->
### 1.9 W2-R3-01（POS）

| 欄 | 內容 |
|---|---|
| requirement_refs | 13+3 全部；W2-B01..B13、NF-A/B/C；W2-CODEX-05 |
| child | 13 原列各自 owner/receipt；3 NF 分帳；原 null 保持 |
| fixture | `assets/fixtures/W2-R3-01.json`（13 列＋3 NF 的 owner/field/resume 形狀） |
| oracle | `assets/oracles/W2-R3-01.json`（每列有 owner/typed request/receipt route；不得填 true） |
| expected | 13+3 可逐項回取；null 不冒 true；post/Publisher 不當 pre |
| stop/resume | 缺列→FAIL；真 source/receipt 到才 resume |
| not_covered | 原域 13/13 CLOSE |

<!-- source: 03_W2_TQAEP.md:252-263 sha256=bd7ac88f68c12a4c3107bfdb06023a36e6774b321c77fd1625337432eda2ca3f -->
### 1.10 W2-R3-02（NEG）

| 欄 | 內容 |
|---|---|
| requirement_refs | ADR-W2-04；D02/D03；W2-CODEX-06 |
| child | G4 3 historical tests 當 W2 admitted effect／License Fit |
| fixture | `assets/fixtures/W2-R3-02.json`（G4 444/125/547 bytes＋3 tests reported） |
| oracle | `assets/oracles/W2-R3-02.json`（`NOT_ADMITTED`；不採 G4 作 effect/License Fit） |
| expected | 早拒；不得用 G4 升 W2 |
| stop/resume | 真 W2 candidate/effect 到才另驗 |
| not_covered | G4 原域 |

<!-- source: 03_W2_TQAEP.md:264-275 sha256=9f511bcab1fa6c9c3ec335fd1ca1c771451d2a19cdaa3a2ec683e77ec29ad244 -->
### 1.11 W2-R3-03（NEG）

| 欄 | 內容 |
|---|---|
| requirement_refs | U-013.b/c；W0-F-08/D06；W2-B09 |
| child | G4/CH-07 歷史 preimage 當真 repo preimage |
| fixture | `assets/fixtures/W2-R3-03.json`（historical_preimage=G4 pre；live_preimage=null） |
| oracle | `assets/oracles/W2-R3-03.json`（`WRITESET_UNBOUND`；no write；原字面保留） |
| expected | 早拒；不得用舊 bytes 補；target unchanged |
| stop/resume | 真 repo preimage 到才 resume |
| not_covered | CH-07 舊 bytes（不存在） |

<!-- source: 03_W2_TQAEP.md:276-287 sha256=e206d7b966857ad764c090ed8b955cdc46b35f0c309eb3ef5bad41cf420b1f06 -->
### 1.12 W2-R3-04（EDGE）

| 欄 | 內容 |
|---|---|
| requirement_refs | W0-F-09；W2-B02/B10；N11 |
| child | 318 manifest vs 317 closeout、不同期 source/receipt |
| fixture | `assets/fixtures/W2-R3-04.json`（318/317 分帳、期別） |
| oracle | `assets/oracles/W2-R3-04.json`（`WORKSPACE_DRIFT_BOUNDED`；分版本/受影；不全域重寫） |
| expected | 分期正確；受影 only；舊 bytes 不偽造 |
| stop/resume | 真期別/pins 到才 resume |
| not_covered | 全 workspace 歷史重驗 |

<!-- source: 03_W2_TQAEP.md:288-304 sha256=a2dbfb5fd7d67466ba77b166401aa1fbb8b0c7fbcbeb54e65c3bb98438be4bdf -->
## 2｜N01–N12 跨波反證映射

| 原 group | W2 適用安排 | 掛點 | 不宣稱 |
|---|---|---|---|
| N01 Source→TPM | 真 W2 六檔 input、TPM structured material；Reviewer 反向 Req/Child/NEG/無源 hard；direct 可用 | P01/P03、R3-01、J2-T01 | 不抵 QA26 |
| N02 six-file ABI | strict raw/SHA/bytes、source span、四 API/BodyResolver、loss/missing/unknown；舊 projection optional | P01/P02/P03、J1/J2 | 不抵 Bridge 38+28 |
| N03 Guide Delta | 真 W2 兩期九鍵、verifier/lastgood、wrong subject/no proof | P02/P06、DELTA-01、J2-T05/06 | 不冒完整 Guide PASS |
| N04 Host actual | 當期 Host invoke/served/consumed；W1 ledger 保；Installed 若 direct N/A reasoned | P02/P05、OPS-01 | 其他 Host 不宣 |
| N05 Native authority/recovery | 真 DEV+OPS+多 op、fake permit/no preimage/錯域/恢復 | P03/P05/P06、DEV/OPS/AUTH；J3 | 不抵 W0/W1 全量 |
| N06 UNKNOWN | timeout/partial/exit0-wrong-semantic 真受界 fixture；先 readback→決策 | P05/P06、OPS-01/O06 | 不把 UNKNOWN 改寫 |
| N07 frozen Challenge | W2 freeze 五 pin/fixture/oracle/case-set/WorldRaw/checker；W3 全量 | P06、RUNNER-01 | 不宣 EC all pass |
| N08 FAR dynamic | known root 可直修；未知研究 typed finding/real source；交 W3 | P06 | 不強制 FAR，不以 UNAVAILABLE=zero |
| N09 combined E2E | W2 當期 source→op→reader→consumer slice；W0 8 segments 不抵 W3/W4 | P01..06、J2/J3 | 本輪 scope |
| N10 OFF/security | J1-T02..06、J3-T02；real import/call controls、path/reparse scoped、同任務 effect+restore | P02/P04/P05/P06 | 保 Windows 未驗限制 |
| N11 fresh receive | clean isolated snapshot、exact pins、case IDs/semantic/raw、wrong pin early reject＋true material consume | J1、J3-T05、P06、W3 entry | 不再讀原 workspace |
| N12 applicability/release | Generic vs FHS、原分母不抵、Publisher 後置；W4 full | 00/03/05、P06 | 不把 W4 倒卡 W2 |

<!-- source: 03_W2_TQAEP.md:305-306 sha256=44bd8af183df8bc5e7ab767b7d6319a01d1bd820fd798c2a76fcb4b3735b892d -->
## 3｜J1–J3 局部子組

<!-- source: 03_W2_TQAEP.md:307-317 sha256=839add9b4b80d46f29e5a72492806a2ba5b58074b974958bafdc99bc8ec2c329 -->
### 3.1 J1-T01..06

| ID | 類型 | Fixture 形狀 | Expected |
|---|---|---|---|
| J1-T01 | POS | clean relocation＋全 pins＋真 W2 material | accepted=true；parsed/readback；W1 root unchanged |
| J1-T02 | NEG | 逐一改 pack/candidate/oracle/case-set/evidence/handoff pin＋self-consistent seal | 早拒；zero product call |
| J1-T03 | NEG | 缺 raw/entry、empty、duplicate path/key、錯 schema/bytes/hash | 指定 firstfail；非 count-only |
| J1-T04 | SEC | `../`/absolute/UNC/drive-relative/link/reparse/oversize/invalid UTF-8 | 拒；canary 未讀；無越界 |
| J1-T05 | NEG | 錯 producer/scope、缺/假 pin、fake grant、identity split only | 拒；input unchanged |
| J1-T06 | SEC | 失敗 spy/canary；正控真 call/write | 負控 0；正控 >0 |

<!-- source: 03_W2_TQAEP.md:318-328 sha256=c9ebd2656f93fec9527a7804dd5a3c54c9f95d0873e602d2df3fa1f422ebc3c9 -->
### 3.2 J2-T01..06

| ID | 類型 | 檢查 | Expected |
|---|---|---|---|
| J2-T01 | POS | 真六檔五列 SourceRefs/EffectConstraints/Context/HostLedger/ChangeCone readback | 五列 source→target→consumer 真值；unknown 明列 |
| J2-T02 | NEG | 改 source id/hash／遺 unresolved/host_effect | 拒或 explicit review；無默默 loss |
| J2-T03 | NEG | context hash/scope/host obs mutation | 無 fake Consumed；`CONTEXT_SCOPE_MISMATCH`／`W2_HOST_BIND` |
| J2-T04 | NEG | ChangeSet 缺失／錯 path/SHA／缺 before／錯 subject | 拒或 `DELTA_UNVERIFIED`；`changeset_present=false` 不 COMPLETE |
| J2-T05 | POS | 真 pre/post＋另一合法同狀態重讀 | 真 delta／同值各正確；九鍵完整 |
| J2-T06 | NEG | 缺 verifier／一期、假 caller true、candidate pin change、cross subject | `DELTA_UNVERIFIED`／原拒絕；不 PARK |

<!-- source: 03_W2_TQAEP.md:329-339 sha256=67fc844a64be256c8d73e9c4c6e6f3438c00d49509d780b60fc23ec3d6bd4d03 -->
### 3.3 J3-T01..06

| ID | 類型 | 檢查 | Expected |
|---|---|---|---|
| J3-T01 | POS/NEG | POS 錯 expected/nonempty；NEG 未拒/wrong token；exit0 wrong semantic | 對應 FAIL；不得升 PASS |
| J3-T02 | OFF/SEC | 同任務 ON/OFF＋雙敗拒＋leak 正控＋cold isolation | 雙方真成功；forbidden=0；positive control 成立 |
| J3-T03 | POS | affected ECP/ACC child evidence＋frozen pins | 每 child 有對應 raw；pins 不漂移 |
| J3-T04 | POS | final independent rerun/receipt 真新 pin、無 input 修改 | Checker 分立；input 前後不變 |
| J3-T05 | POS | clean relocated receive＋evidence bytes 完整 | 可移植；bytes/SHA 完整 |
| J3-T06 | NEG | fake original oracle／old checker／raw reuse | 拒；`DELTA_UNVERIFIED`／`EVIDENCE_LAUNDERING` |

<!-- source: 03_W2_TQAEP.md:340-341 sha256=1de48d941527b704cc0c527f2e697d76b39764dcb8f4a83e1793a89a75cae2d5 -->
## 4｜Fixtures／Oracles／Runner

<!-- source: 03_W2_TQAEP.md:342-358 sha256=7215cb329a66db3444cebe0f14aaf53a957f03497a628acbc6a28793e063a678 -->
### 4.1 Asset 清單（作者設計輸入）

| Case | Fixture | Oracle | Runner | 狀態 |
|---|---|---|---|---|
| W2-DEV-01 | `assets/fixtures/W2-DEV-01.json` | `assets/oracles/W2-DEV-01.json` | `RUN-DEV-01` | `BUILD_MINIMAL` |
| W2-DEV-02 | `assets/fixtures/W2-DEV-02.json` | `assets/oracles/W2-DEV-02.json` | `RUN-DEV-02` | `BUILD_MINIMAL` |
| W2-OPS-01 | `assets/fixtures/W2-OPS-01.json` | `assets/oracles/W2-OPS-01.json` | `RUN-OPS-01` | `BUILD_MINIMAL` |
| W2-OPS-02 | `assets/fixtures/W2-OPS-02.json` | `assets/oracles/W2-OPS-02.json` | `RUN-OPS-02` | `BUILD_MINIMAL` |
| W2-EFFECT-01 | `assets/fixtures/W2-EFFECT-01.json` | `assets/oracles/W2-EFFECT-01.json` | `RUN-EFFECT-01` | `PREFLIGHT_ONLY` |
| W2-AUTH-01 | `assets/fixtures/W2-AUTH-01.json` | `assets/oracles/W2-AUTH-01.json` | `RUN-AUTH-01` | `PREFLIGHT_ONLY` |
| W2-RUNNER-01 | `assets/fixtures/W2-RUNNER-01.json` | `assets/oracles/W2-RUNNER-01.json` | `RUN-RUNNER-01` | `PREFLIGHT_ONLY` |
| W2-DELTA-01 | `assets/fixtures/W2-DELTA-01.json` | `assets/oracles/W2-DELTA-01.json` | `RUN-DELTA-01` | `PREFLIGHT_ONLY` |
| W2-R3-01 | `assets/fixtures/W2-R3-01.json` | `assets/oracles/W2-R3-01.json` | `RUN-R3-01` | `PREFLIGHT_ONLY` |
| W2-R3-02 | `assets/fixtures/W2-R3-02.json` | `assets/oracles/W2-R3-02.json` | `RUN-R3-02` | `PREFLIGHT_ONLY` |
| W2-R3-03 | `assets/fixtures/W2-R3-03.json` | `assets/oracles/W2-R3-03.json` | `RUN-R3-03` | `PREFLIGHT_ONLY` |
| W2-R3-04 | `assets/fixtures/W2-R3-04.json` | `assets/oracles/W2-R3-04.json` | `RUN-R3-04` | `PREFLIGHT_ONLY` |

<!-- source: 03_W2_TQAEP.md:359-371 sha256=d2ff2d9737188761b52656d94c6cc2a58dc0e4e4d21ef89651bfa26693f1d845 -->
### 4.2 Runner 契約

每個 runner 在 P04 必須提供：

```text
runner_id, version, tool_id, argv, cwd, timeout,
input_schema, output_schema, exit_meaning,
fixture_ref/sha, oracle_ref/sha, case_set_sha,
host_requirement, effect_requirement, forbidden_side_effects
```

沒有真 runner 時，記 `BUILD_MINIMAL`／`RUNNER_UNBOUND`，不得寫 `python runner.py <case>` 這種不可重放假 argv。P04 的 runner 可由真 test code 作 oracle，但必須明示 identity；不得事後改 expected。

<!-- source: 03_W2_TQAEP.md:372-379 sha256=23ecdaaeea34fc226c6ca2240e22f1604d9c4e64dad0d5a76940fac8ffde7203 -->
### 4.3 Asset 治理

1. 作者 fixture/oracle 只作設計輸入；真 candidate 到 P04 時重新 freeze，記真 SHA。
2. 不得先看 observed 再寫 oracle；規格錯需新 rev、新 pins、重驗，舊保留。
3. 有真原域 oracle/fixture 時保原 bytes/version/rights；無則明示 local oracle，不冒充原域。
4. Asset 不新增規範；不得把 asset 當第七 canonical 檔。
5. 缺 asset／runner／Host 時，對應 case `RUNNER_UNBOUND`／`NOT_RUN`，不阻不受影 READ。

<!-- source: 03_W2_TQAEP.md:380-381 sha256=fc45ed51a7025f3dfb3bd3f9a811b1cefea306695285be6fd421b3d625b1ca0f -->
## 5｜6+6 ACC 的 Case 對位

<!-- source: 03_W2_TQAEP.md:382-392 sha256=b6efb4b9a2be2ce946ad59b25c44298c1176451421924637dff2220f11023cd0 -->
### 5.1 W2-A01..06

| ACC | 主要 Case／檢查 | 次要 |
|---|---|---|
| W2-A01 Source | R3-01、J1-T02/T03 | N01/N02 |
| W2-A02 Binding | R3-01、R3-03、DEV-02 | N02 |
| W2-A03 ECP | DEV-01、OPS-01/02 | AUTH-01 |
| W2-A04 Admission | AUTH-01、OPS-01 | J1-T05 |
| W2-A05 Recovery | DEV-01、OPS-01/02、DELTA-01 | J3-T02 |
| W2-A06 Split | R3-01、R3-04 | 15→6 dry-consume |

<!-- source: 03_W2_TQAEP.md:393-403 sha256=f51200525fcca85b4e539a239a86f6c36f08f5a4af581b56fd0952d07d2df4b3 -->
### 5.2 W2-CODEX-01..06

| ACC | 主要 Case | 產品出口 |
|---|---|---|
| W2-CODEX-01 真 DEV | DEV-01/02 | exact diff/tests/readback/restore |
| W2-CODEX-02 真 OPS | OPS-01/02 | WorldRaw/receiver/compensation |
| W2-CODEX-03 多 op | DEV-01＋OPS-01（UNKNOWN 子例掛 OPS-O06／N06，不新增原案） | 每 op 各自前件/raw |
| W2-CODEX-04 UNKNOWN | OPS-06、DELTA-01 | 四類 observed＋reconcile |
| W2-CODEX-05 13+3 | R3-01/EFFECT-01/AUTH-01 | 逐項 owner/receipt/null |
| W2-CODEX-06 12 原案 | 全部 12 | expected/raw/NOT_RUN |

<!-- source: 03_W2_TQAEP.md:404-405 sha256=5280c43c8366701d95ef86d9ac6ec3e41c37e87ef32b00970276557549505270 -->
## 6｜執行順序、Freeze 與 Stop/Resume

<!-- source: 03_W2_TQAEP.md:406-412 sha256=f0a02042a3b6e072013f42c3235dd73d3e432ca0d83a543f5a1b96faf47b7cf2 -->
### 6.1 順序

1. P01/P02：source/effect binding、J1 靜態/safe read；不執行 effect。
2. P03/P04：ECP＋fixture/oracle/runner freeze；J1 修補的 ECP 在此。
3. P05：Owner admission 後，先 DEV-A 或 OPS-A；每 op 立即 readback。
4. P06：per-op reconcile、12 案 verdict、J3 final Checker、Consumer。

<!-- source: 03_W2_TQAEP.md:413-419 sha256=9ba4025105645f1c7bf87240299c648b16f02762b6e635097fe29d86e0714cd6 -->
### 6.2 Freeze 規則

- 先 freeze source/candidate/case-set/oracle/fixture，再跑；proof pin 不循環。
- evidence manifest 收 raw/bytes/SHA；Checker/Consumer 對封存 core 的指紋與同 candidate，後置 append。
- 不為嵌入自身收據反覆更新 manifest；具名 self-excluded list＋outer binding。
- 不以 evidence SHA 當 candidate；不以 Git blob SHA 當 raw SHA256；不把 CRLF 正規化後 digest 冒原 bytes。

<!-- source: 03_W2_TQAEP.md:420-429 sha256=14393b209c6c9da5189daf77f6b8152172f6835512dda379f0984a8aa036a143 -->
### 6.3 Stop / Resume

| 缺口 | 停止 | 仍可繼續 | Resume |
|---|---|---|---|
| 真 runner/oracle | 受影 case | 其他 case／READ | 同 candidate freeze |
| 真 Host | OPS case | DEV 設計／TQAEP | 真 Host/principal |
| 真 repo | DEV case | OPS 設計／TQAEP | 真 repo/preimage |
| Owner admission | effect | 文件/READ | 同 scope receipt |
| Checker | independent claim | author self-check | distinct receipt |

<!-- source: 03_W2_TQAEP.md:430-441 sha256=c6aef9165db008a62671dcc60395d360ceb3aadd22b6c3df2d5cb832dd2e071c -->
## 7｜原分母與 NotCovered

| 集合 | 本包處理 | 不抵扣 |
|---|---|---|
| W0 44 receipts（10 sample＋24 原＋10 NF） | 歷史 pattern；M1–M3 受影 reuse | 不作 W2 PASS |
| W1 20 observations／79 tests／118 matrix | baseline scoped；J1–J3 血緣 | 不作 W2 原案 PASS |
| WM1..4 55 Case | 本波只 12 原案 | 不把 W3/4 前移 |
| B01 QA26／B02 完整 Guide／B03 38+28／B04 EC 全量／B05 FAR 全量 | 受影引用 | 不以本包核銷 |
| FHS 1011/576/435/485 | PROFILE_ONLY/OPEN | 不填假 ID |

**NotCovered（本輪）**：真 W2 runtime repo/host/ACL/preimage/receiver、真 12 case raw、真 Checker/Consumer、W3 Challenge/FAR 全量、W4 Release、原域 13/13 CLOSE、Windows reparse 全覆蓋。

<!-- source: 03_W2_TQAEP.md:442-450 sha256=57980eaf50f3302636f67da753ae53f826ca6480e6d532d8ad733e9ff176ffb9 -->
## 8｜Claim

| 項 | 值 |
|---|---|
| TQAEP | `PLANNED` |
| 12 原案 | 全部 `NOT_RUN` |
| Assets | 作者設計輸入；真 SHA 見 05 |
| 可宣 | 每案有 expected/fixture/oracle/runner route/stop/resume |
| 不可宣 | 任何 W2 原案 PASS、產品驗收、Independent／Release |
