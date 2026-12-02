# OPS ECP Contract

- subject_id: `FHS-5_PLP/W1`
- scope: `W1-NF-01`
- profile: `GENERIC_CODEX_NATIVE_FIRST`
- manifest_sha256: `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc`
- source_set_sha256: `a176836bf54cd5ebcbed02d96fabd25d7e310f858db1fa5c221c36463e832428`
- manifest_identity_sha256: `976615d84cdb1da4ece22f9c8141493852dd9c8124b2f55fbf876e1d4481a6e2`

<!-- source: 02_W1_OPS_ECP.md:1-8 sha256=62fd4b5407b2a42ba0f1d3b38a48a59a909e25af89f3add07adc29bdecde37e3 -->
# 02_W1_OPS_ECP｜G3 OPS29／Host 真消費

| 欄 | 值 |
|---|---|
| candidate | `W1-G3-PCNF-r2` |
| status | `PACK_PRIMARY_AUTHORIZED_FOR_SCOPED_CONSTRUCTION`；OPS protected `NOT_ADMITTED` |
| basis | B4 §4.4.3、S1/W1/02、M1 §05/08、N08 §05/08、G18 |

<!-- source: 02_W1_OPS_ECP.md:9-19 sha256=539aa71b8d58ff501f7d180863dea0df5ea45b33bf48144170079c8ed046f944 -->
## G3-0 O1–O6

| O | 真操作／資料 | 觀測／拒收 |
|---|---|---|
| O1 probe/applicability | actual HostID／version／entry／loader、principal／ACL／epoch／policy／receiver ABI；U-017 九 child＋U-028 三 child | `OPS-APP/EFF/PRE/CON/RB01`；no fake installed／epoch；ChatGPT／CODEX／Hermes 分開 |
| O2 register/bind/activate | 只有 actual needed＋authorized install／activate／register／load／bind；已有不強裝；exact scope／expected／restore | `OPS-OP01..03/REC01/02`；真 installer／loading／binding receipts；wrong alias／scope 拒 |
| O3 invoke | 具名 true entry；two distinct work packs（非固定 briefcheck）；exact argv／cwd／env／timeout／exit／stdio | `OPS-OP04`；local tool probe 不算 product invoke |
| O4 serve | 真 payload／body bytes／identity／scope echo／semantic result／served_at | `OPS-OP05/RB02`；exit0 不等 served |
| O5 consume | 分立程序真 parse／use／readback；consumer id、same scope actual next；每 Host 7 stages＋evidence class | `OPS-OP06/POST01..05`；只 hash／summary／同 producer 自簽拒 |
| O6 stop/recovery | install／uninstall／registration／unbind／process／config／output exact pre/post／restore；UNKNOWN reconcile；scoped resume | `OPS-REC01..04/STOP/RESUME`；N11 fresh receive 不證 recovery；無 grant 不做 |

<!-- source: 02_W1_OPS_ECP.md:20-23 sha256=18b9da50446701ec8e6d05f168b701191ea5f15d40e7543661a0f0523e68fdf0 -->
## G3-1 29 OPS 原義

29 = `OPS-APP-01`、`OPS-EFF-01`、`OPS-PRE-01..05`、`OPS-CON-01..03`、`OPS-OP-01..06`、`OPS-POST-01..05`、`OPS-RB-01..02`、`OPS-REC-01..04`、`OPS-STOP-01`、`OPS-RESUME-01`。每列原 statement／pre／post／NEG 從 G18 S1 `02_W1_OPS_ECP.md` L90–118 回取；本 G3 只給 grouping。

<!-- source: 02_W1_OPS_ECP.md:24-31 sha256=c336cf625783c0f18cb5a4775755f37a16f1a5024ac8f6969c3f1b423d19b2dd -->
## G3-2 Host 分帳

- U-017 三 Host × Loaded/Invoked/ActualServed 九 child 原名；U-028 Hermes Kanban/Delegation/Swarm 三 child；3×7 21 格另帳。
- ChatGPT Chat／Work 原承諾另 scope，不以九種平台分類替換 9 child。
- CODEX actual 兩包歷史 G12 只 historical；nested Codex 缺 file reader，不能自動宣 current loaded/served。
- 其他 Host 只 DEFER／NotCovered 並附 source；不能全部 NA 避到期義務。
- install／activate 缺權只停該 op；不建 service。

<!-- source: 02_W1_OPS_ECP.md:32-46 sha256=c24adce0eebf5c3222d74d179bc62df1cf578b7dcbbe83a78cae7b1712894e8d -->
## G3-3 CP-D

- CP-D05：原九 child／三 child／21 格逐名保留，不替換。
- CP-D09：G10 遠端 modules 只 PORT；本地 `W1/impl` 只有 reference。
- CP-D11：Host／revoke 原狀態保留；`-01` terminated、`-02/-03` 舊 scope、`-04` pending。
- CP-D12：B10 reader capability PRE；actual readback POST。

來源：S1/W1/02、M1 §05/08、B4 §4.4.3、G18。證據見 [E01](../../02_EVIDENCE/E01_來源原義_跨包差額與證據.md)、[E02](../../02_EVIDENCE/E02_編包取證_驗收_交接.md)。

---

> **整合宣告**：本檔是當期唯一規範正文。下列 0A–0D 為原 S1 受影條款之整併，不再引用外部 S1 正文；其後為原 NF 正文。原 ID／Child／NEG／Exception／Case／Profile／HOLD／CR 全數保留，歷史 bytes 以 E01 §1 的 exact pin ／ locator 保存，不作並行主用。

---

<!-- source: 02_W1_OPS_ECP.md:47-50 sha256=080243b5c14f910291e7c129f30c2bc897d0263a7d97cbfb41a94e5f6e6789cd -->
## 0A｜OPS ECP 的受影增量（已整併）

原 29 個 OPS ECP ID（`OPS-APP-01`…`OPS-RESUME-01`）與 O1–O6 全保留；本節只加 Host 分帳與當期 admission。

<!-- source: 02_W1_OPS_ECP.md:51-59 sha256=ddd2ede0116bfe276332e11630914c8234672e464989690cb01f3f1be16f6381 -->
### 0A.1 Host 觀測的歷史與當期

| Host | 歷史狀態 | 當期判定 |
|---|---|---|
| CODEX | `OBSERVED_LOCAL`（CLI 可執行）；W1 entry 未建 | 歷史；S2 需真 entry/invoke |
| GPT CHAT | `NOT_OBSERVED` | 不互抵；需真 manifest/consumer |
| GPT WORK | `NOT_OBSERVED` | 不互抵 |
| HERMES | `DEFERRED` | 三 child 分列；不阻 CODEX |

<!-- source: 02_W1_OPS_ECP.md:60-63 sha256=dc59ea2f3d35fe99613f1495aeb6217250355bd581db478d23e39379c929e9a3 -->
### 0A.2 每 op admission

真 HostID／version／entry／loader manifest、principal／ACL、policy epoch、receiver ABI、pre/post world state、Owner scope。`Installed` 不因 `Selected` 推定；`ActualServed` 不因 exit 0 推定；`Consumed` 不因收到 bytes 推定。

<!-- source: 02_W1_OPS_ECP.md:64-72 sha256=8070abc075132193a56285ae00fec39f45d1211b50b3b6ce71b39192e70f0293 -->
### 0A.3 安全與 recovery

| 項 | 要求 |
|---|---|
| 撤權 | Owner 撤權或 ACL 拒絕即停該 Host 該 stage；不得換 root／工具 |
| recovery | install/register/bind 必須有對應 uninstall/unregister/unbind 或 `REASONED_NA`；`git revert` 不適用 |
| UNKNOWN | 先 readback/reconcile；不得盲 retry；worker 未結束不解除隔離 |
| 跨 Host | CODEX／GPT CHAT／GPT WORK／HERMES 各自 raw；不得一格拉三格 |

<!-- source: 02_W1_OPS_ECP.md:73-82 sha256=ad0cdaef3078f144760702a653d49eb7679391360f6eb950693d183a3a7277c9 -->
### 0A.4 不宣稱

`HOST_PASS=NO`、`CONSUMED=NOT_RUN`、`HERMES_COMPATIBILITY=NOT_CLAIMED`。

---

---

> 以下為整併後之當期正文（原 NF 全文；僅移除競爭主用與歷史前言，規範內容不減）。

<!-- source: 02_W1_OPS_ECP.md:83-101 sha256=e452ecde345ea31abc968912046b8a0a58d0dacf707637f771c19d9348f59b73 -->
## 1｜Host／Principal／Policy／Receiver（真 probe）

| 欄 | 實際值 | 證據／限制 |
|---|---|---|
| OS | Windows（本機） | Python 3.11.9／Git 2.53.0.windows.1 |
| 主 Host | CODEX CLI `codex-cli 0.164.0` | `codex --version`；僅 Selected，非 W1 plugin loaded |
| 第二 Host | 無正式 GPT CHAT/WORK/HERMES 掛載 | 各自 `NOT_OBSERVED`；不互抵 |
| Principal | 本機 sandbox 使用者（非原 Host principal） | 不 dump 帳號／環境；原域 principal `UNBOUND` |
| ACL | 來源根唯讀；原 `FHS-5_Workspace` 讀可、寫 DENIED；**W1 worktree `FHS-5_W1_NF_r2` 寫 OK**；交付根可寫 | 真寫入 probe；W1 DEV/invoke 已實際開始 |
| Policy／Epoch | `UNBOUND` | 無具名 policy service；不造 epoch；以實際 policy 檔案／sandbox 設定為可得替代，未得記 UNVERIFIED |
| Receiver ABI | `W1/impl/w1_nf_reader.py` 的 `inspect` JSON 已作 receiver candidate；獨立 consumer 尚未建 | `PARTIAL_LOCAL`；D4 補 |
| Output root | 本輪 `outputs/.../evidence`；產品階段由 Owner 指定隔離根 | 不寫全域 |
| 安裝狀態 | W1 plugin 未安裝；native CLI entry 已實跑 | 不強制 install；`REASONED_NA_NATIVE_ENTRY` 非 PASS |
| 網路 | 受限 | GitHub push／release `NOT_ADMITTED` |

**本輪 OPS 結論**：可做 read-only probe 與文件；真 Host activation／invoke／serve 不成立，因 W1 entry 未建且無原 Host ACL／principal。此為真缺口，不以 `install` 模板補造。

---

<!-- source: 02_W1_OPS_ECP.md:102-141 sha256=a64fe0e5d19e8948afc00051d369a6a4280961e22e0813f6dab7e45fce1cbf47 -->
## 2｜29 個原 OPS ECP ID：逐原義 Native 承接

> 讀法同 01：原義取自舊 `04_OPS_ECP.md` 與 W1M §02.4B；每列保留 live Host 安全責任，不因 `PROFILE_ONLY`／`DEFER_HOST` 消失。`O#` 指 §3。

| ID | 原義 → Native 承接（operation／目標） | Pre（真前件） | Post／Readback | Recovery／NEG | 步 |
|---|---|---|---|---|---|
| `OPS-APP-01` | Applicability：判本 Host／階段是否真適用；非一律 N/A。ledger 記 host/stage/scope。 | Host probe | `applicability.json` | 全 N/A 掩真 effect → `HOST_PENDING` | O1 |
| `OPS-EFF-01` | Host effect tokens：明示 install/register/bind/invoke/serve/consume/restore；未知拒。 | manifest／Host policy | effect token＋來源 | 未知當 READ → `EFFECT_UNBOUND` | O1 |
| `OPS-PRE-01` | Precondition 1：真 HostID、version、entry、loader manifest、installed applicability。 | `codex --version`、entry probe | `host_probe.json` | 假 installed → `HOST_PENDING` | O1 |
| `OPS-PRE-02` | Precondition 2：真 principal／ACL／output root；不以 sandbox 身份冒原域。 | ACL probe | principal／acl／root 記錄 | 無權仍 invoke → `FALSE_AUTHORITY` | O1 |
| `OPS-PRE-03` | Precondition 3：當期 Owner grant；原域 typed receipt 另帳。 | grant ref | `authority.json` | 以 ECP 當 grant → `ECP_NOT_GRANT` | O1 |
| `OPS-PRE-04` | Precondition 4：真 policy／epoch 或可回取 policy identity；UNKNOWN 先 reconcile。 | policy 檔／設定 | `policy_ref` 或 `UNVERIFIED` | 造 epoch → `POLICY_EPOCH_FABRICATED` | O1 |
| `OPS-PRE-05` | Receiver ABI：描述 consumer 的 input／output／readback／scope echo；pre/post world raw 讀法。 | ABI 文件 | `receiver_abi.json` | 只 hash 無內容 → `CONSUMER_UNVERIFIED` | O1/O5 |
| `OPS-CON-01` | ChatGPT：各自真格位／manifest／installer／consumer，不與 CODEX 互抵；保留原 ChatGPT 血緣。 | 真 host 掛載 | `NOT_OBSERVED`／各自 raw | 以 CODEX 抵 ChatGPT → `HOST_ABI_DRIFT` | O1 |
| `OPS-CON-02` | Codex：真 native/plug-in entry、principal、receipt；W1 entry 未建則 `BUILD_MINIMAL`。 | CLI／entry help | Selected/Invoked raw（建後） | skill bytes 冒 Loaded → `HOST_PENDING` | O1–O5 |
| `OPS-CON-03` | Hermes：三 child Kanban／Delegation／Swarm 後置；不抵 CODEX。 | Hermes 掛載 | `DEFERRED`＋三 child | 一格拉三格 → `REQUIRED_CHILD_MISSING` | O1 |
| `OPS-OP-01` | Host operation 1：僅真需要且受權才 install/activate；已可用不強裝；記 installer/activation raw。 | Host policy／preimage | installer ref／pre/post | 靜默安裝 → `UNAUTHORIZED_INSTALL` | O2 |
| `OPS-OP-02` | Host operation 2：register/load，記 manifest／version／LoadedSHA；不假 plugin loaded。 | loader API | registration＋loaded_sha256 | 名稱相似認同 → `W1_PLUGIN_ALIAS` | O2 |
| `OPS-OP-03` | Host operation 3：bind subject/scope/identity/policy；binding 不創 Grant。 | scope／policy | binding record＋scope echo | 擴 scope → `SCOPE_DRIFT` | O2 |
| `OPS-OP-04` | Host operation 4：真 invocation argv／cwd／env／timeout／exit／stdout／stderr。 | entry／inputs | `invoke_raw.json`＋SHA | 錯 scope／timeout 盲重試 → `INVOCATION_UNVERIFIED` | O3 |
| `OPS-OP-05` | Host operation 5：actual served bytes、scope echo、served_at；語義錯不宣 served。 | invoke 完成 | `served_raw`＋served_sha256 | 以 exit 0 冒 served → `SERVED_UNVERIFIED` | O4 |
| `OPS-OP-06` | Host operation 6：獨立 consumer parse/use/readback；不同 consumer 與 maker 分立。 | served raw | `consumed.json`＋readback | 只 hash 不比內容 → `CONSUMER_UNVERIFIED` | O5 |
| `OPS-POST-01` | 7-stage row per host：每 Host 七階段各自證據或 `REASONED_NA_NATIVE_ENTRY`；不跳階。 | 每階段 raw | 21 格 ledger | 一階抵另一階 → `HOST_ABI_DRIFT` | O5 |
| `OPS-POST-02` | Evidence class only：`OBSERVED_LOCAL`／`HOST_RAW`／`CONSUMER_ACTUAL` 等不互推。 | 證據分類 | class＋locator | policy unit 冒 E2E → `EVIDENCE_LAUNDERING` | O5 |
| `OPS-POST-03` | Independent consumed：consumer 與 checker 不同責任；不以同一 raw 生成器自簽。 | 分立主體 | independent receipt | 作者自簽 → `FALSE_INDEPENDENT` | O5 |
| `OPS-POST-04` | Hermes 3 child rows：Kanban／Delegation／Swarm 各 observation／consumer／ExpectedRaw／NEG／owner。 | Hermes 環境 | 三列 | 合併 → `REQUIRED_CHILD_MISSING` | O5 |
| `OPS-POST-05` | No install/service raw：未安裝／未服務就明示，不以本地 probe 代。 | probe 結果 | `NOT_INSTALLED`／`NOT_OBSERVED` | 以容器 probe 冒 Host → `HOST_PENDING` | O5 |
| `OPS-RB-01` | Container probe：只證本機能力（Python／Git／CLI），不證服務。 | 版本命令 | `container_probe.txt` | 升格 Host → `HOST_PENDING` | O1 |
| `OPS-RB-02` | Host readback：真 host entry／served／consumer readback，不用作者 summary。 | host raw | readback json | 摘要冒 raw → `EVIDENCE_LAUNDERING` | O4–O5 |
| `OPS-REC-01` | Host recovery 1：install／activation 依原 Host uninstall／rollback；保 preimage。 | installer ref／preimage | post-restore readback | `git revert` 代 → `RECOVERY_KIND_MISMATCH` | O2/O6 |
| `OPS-REC-02` | Host recovery 2：registration／binding 回復；無效果則記 `REASONED_NA`。 | registration record | unregister／unbind raw | 留孤兒 binding → `RECOVERY_INCOMPLETE` | O6 |
| `OPS-REC-03` | Host recovery 3：service／process／config／output 復原與讀回。 | pre world | pre/post world SHA | 刪 log 代 → `EVIDENCE_LOSS` | O6 |
| `OPS-REC-04` | Host recovery 4：UNKNOWN／partial 先 reconcile，再同 grant compensation；不盲重試。 | 狀態讀回 | reconcile 記錄 | 盲重試 → `UNKNOWN_BLIND_RETRY` | O6 |
| `OPS-STOP-01` | Stop scope：只停受影 effect／Host／stage；其他合法工作繼續。 | 缺口定位 | stop ledger | 全域 HOLD → `OVERBLOCK` | O6 |
| `OPS-RESUME-01` | Typed resume predicate：同 subject/scope/host/policy 的真 receipt 或新 grant；不靠假 ACK。 | resume 證據 | resume record | `permit=true` 補位 → `FALSE_AUTHORITY` | O6 |

**合計 29／29**；原 21 格與 U-017／U-028 不減。

---

<!-- source: 02_W1_OPS_ECP.md:142-154 sha256=9007cabfec7320d8be25e0340fd792d17983b7bfa93b3d8030f71a93f0bdfda7 -->
## 3｜O1–O6 操作

| 步 | Operation | 真 Input／Command（或發現路徑） | Post／Readback | Recovery |
|---|---|---|---|---|
| `O1` | Read/probe | `codex --version`、`python --version`、`git --version`、`Get-Command codex,openspec`；entry `--help`；ACL／principal／output root probe；H0 真接收 | `host_probe.json`（version/entry/acl/principal/policy/receiver）；不升格 installed | 無 effect；不 install |
| `O2` | Activate（條件適用） | 既有 entry 優先；真需 install/register/bind 時：installer/loader 真命令＋version＋rights＋Host 寫入範圍＋preimage＋Owner 授權 | installer／registration／binding raw＋LoadedSHA | uninstall／unregister／unload／restore；`git revert` 不算 |
| `O3` | Invoke | W1 entry（建後）argv／cwd／env／timeout；只讀或受權 output | `invoke_raw.json`：exit／stdout/stderr SHA／scope | 停受影；readback 後才重試 |
| `O4` | Serve | 真 served bytes、scope echo、source locator、structured errors | `served_raw`＋served_sha256＋served_at | host-specific restore |
| `O5` | Consume | 獨立 consumer parse/use 實際材料＋受界任務＋readback；第二不同包 | `consumed.json`＋action/readback；錯 pin 拒 | 刪本次 output；重讀 |
| `O6` | Restore/Unknown | 依原操作 compensation；pre/post world；UNAVAILABLE／UNKNOWN 保狀態 | 原 preimage／absent 讀回 | 不可恢復或越權即停；不 destructive reset |

---

<!-- source: 02_W1_OPS_ECP.md:155-171 sha256=0149e1b6a4bab09246dc7fabfc062540612cbb5319446ced0a575112b5b2230b -->
## 4｜Host 矩陣、21 格與 child

| Host | Selected | Loaded | Installed | Bound | Invoked | ActualServed | Consumed |
|---|---|---|---|---|---|---|---|
| CODEX | `OBSERVED_LOCAL`（codex-cli 0.164.0） | `NOT_OBSERVED`（W1 未作 plugin loader 載入） | `REASONED_NA_NATIVE_ENTRY`（CLI 內建；非 PASS） | `OBSERVED_LOCAL`（worktree/scope） | `OBSERVED_LOCAL`（`w1_nf_reader.py inspect`） | `OBSERVED_LOCAL`（inspect JSON／context bytes） | `NOT_OBSERVED`（獨立 consumer 未建） |
| GPT CHAT | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` |
| GPT WORK | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` | `NOT_OBSERVED` |
| HERMES | `DEFERRED` | `DEFERRED` | `DEFERRED` | `DEFERRED` | `DEFERRED` | `DEFERRED` | `DEFERRED` |

**U-017 九 child**（原名保留）：ChatGPT／Codex／Hermes × Loaded／Invoked／ActualServed。每 child 需 `observation／consumer／ExpectedRaw／NEG／owner`；本輪全 `NOT_OBSERVED`。

**U-028 三 child**（原名保留）：Hermes `Kanban`／`Delegation`／`Swarm`。三格各有 raw、consumer、ExpectedRaw、NEG、owner；不得以一格拉三格；本輪 `DEFERRED`。

**GPT CHAT/WORK**：各自真 plugin/host evidence；不得以 CODEX CLI 或本包文件代替。**HERMES Compatibility**：CODEX 主工程全波完成後另測，非 W1 建造前件。

---

<!-- source: 02_W1_OPS_ECP.md:172-179 sha256=0b36d4907293869893cbc87a0a0b418fb68daddab022e0737882c1ca7271e097 -->
## 5｜安全、停止與恢復

- `skill bytes` ≠ `Loaded`；`exit 0` ≠ `ActualServed`；`served` ≠ `Consumed`；`hash 相同` ≠ `consumer 實際使用`。
- 錯 principal／ACL／scope、未知 effect、無 output root、無 entry → 停受影 effect；其他合法 READ／DRAFT 繼續。
- 復原：以原 Host uninstall／rollback／service restore，記 before/after world SHA；`git revert` 不是 OPS 恢復。
- UNKNOWN：先真 readback／reconcile；已成效 no-op；未成效且同 grant、同 preimage 才補償或重試一次。
- Resume：同 subject/scope/host/policy 的真 typed receipt 或新 grant；不靠 `permit=true`、public commit、skill 可讀、作者 CLI exit 0。
- 本輪無 installer／service raw；CODEX 的 invoke/serve 只到 local reader，`Consumed` 仍是 `NOT_OBSERVED`；不以 local probe 升格為 independent。
