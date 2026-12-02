# Product SPEC

- subject_id: `FHS-5_PLP/W2`
- scope: `W2-NF-01`
- profile: `GENERIC_CODEX_NATIVE_FIRST`
- manifest_sha256: `7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0`
- source_set_sha256: `baba9dd3b36fa6be47545220e71d7f1cbd9ff4abd5b85191d79c714f3c1c021f`
- manifest_identity_sha256: `e47e825e99ffec07496f570523eeed0f856f75349e6815c81e47fb28b8449134`

<!-- source: 00_W2_PI_PD.md:20-38 sha256=91b7c3907c87e81fbe1e365508315d6b22a2ab788e58e0d5568f9c700030c865 -->
## G3-2 原義與原 ACC

原 `W2-A01..06`＋`W2-CODEX-01..06` 保原名；`W2-ACC-01..12` 只 local checklist alias：

| 原 ACC | 原義務 |
|---|---|
| `W2-A01` Source | 17 源可回取、原 13 前件列全 |
| `W2-A02` Binding | 13 每列 typed request／Owner／Resume；actual null 不冒 true |
| `W2-A03` ECP | DEV／OPS 分列 pre/post/write-set/readback/recovery |
| `W2-A04` Admission | issuer／WO／admission 分責；未授權 `NOT_ADMITTED` |
| `W2-A05` Recovery | UNKNOWN 先 reconcile；Host-specific |
| `W2-A06` Split | 15→6 真欄義＋6 WP dry-consume |
| `W2-CODEX-01` | 真 DEV apply/test/reverse/restore |
| `W2-CODEX-02` | 真 OPS receive/pre/post/compensation |
| `W2-CODEX-03` | 多受界 op；每 op pre/post/permission/recovery |
| `W2-CODEX-04` | UNKNOWN 四類 observed／reconcile |
| `W2-CODEX-05` | 13+3 逐項 producer/receipt/null/phase |
| `W2-CODEX-06` | 12 original cases exact ID/kind/expected/raw |

<!-- source: 00_W2_PI_PD.md:211-212 sha256=512eb0307e9607db83d327960e446dcd9d00ff9e22f021370d711329a107eaa5 -->
## 1｜Goal／JTBD／FUO／Non-goals

<!-- source: 00_W2_PI_PD.md:217-227 sha256=4b5872f9bc212c4563a56e66d377a52ca7dcd2d0eeed997bcd6eebc0506544a5 -->
### 1.2 Wave Goal

在 W2 當期真實環境中完成：

1. **真 DEV**：真 repo/HEAD/dirty/ACL、exact write set、preimage、最小 patch、受影測試、postimage/diff、reverse patch 與 restore 讀回。
2. **真 OPS**：真 HostID／OS principal／policy epoch／receiver、host pre-state、原子 effect、WorldRaw post、consumer readback、host-specific compensation。
3. **多個受界 op**：同一 Owner 授權內至少一 DEV＋一 OPS（或同域多次），每個 op 各自 admission/pre/post/readback/recovery；不是 blanket permit。
4. **UNKNOWN 真處理**：timeout、partial、exit 0 但語義錯、host policy 變更，先 readback，再決定 verify／retry／compensate／stop。
5. **13+3 逐項承接**：每項有 original ref、Native equivalent、producer、consumer、適用時點、receipt 型別、缺件 firstfail、owner、resume。
6. **12 原案完整**：POS/NEG/EDGE 各有 expected predicate、fixture/oracle/runner 或具名 `BUILD_MINIMAL`／`NOT_RUN`；不以 W0／W1 舊案抵扣。

<!-- source: 00_W2_PI_PD.md:228-238 sha256=92290bfb7eebf015ec613d7cb22cd3849fbb3c050640cbdf2aa414742ea0e511 -->
### 1.3 本波 FUO（產品層，非作者層）

| FUO | 可觀察出口 | 非法替代 |
|---|---|---|
| W2-CODEX-01 真 DEV | exact diff/write set、preimage、patch、affected tests、post readback、reverse/restore | 只有 `git diff`、G4 類比、caller HEAD |
| W2-CODEX-02 真 OPS | host pre/post WorldRaw、receiver receipt、readback、compensation | CLI exit 0、`git revert`、只列檔名 |
| W2-CODEX-03 多 op | 每 op 各自 admission/pre/post/readback/recovery | 一次 blanket permit、重放同 key 充數 |
| W2-CODEX-04 UNKNOWN | timeout/partial/exit0-wrong-post 真受界觀測＋reconcile 分支 | 未讀世界就 retry、把 UNKNOWN 改寫 |
| W2-CODEX-05 13+3 | 逐項 typed ref／Owner／receipt／缺件路由 | 13/13 全填 true、另造 16 個全域 Gate |
| W2-CODEX-06 12 原案 | 逐案 expected／raw／verdict／NotCovered | 以 W0 44 或 W1 19 抵 W2 |

<!-- source: 00_W2_PI_PD.md:239-251 sha256=b8765da590967c009a8261c1fdc6593dcaa12c7f7a184ed8710b599acf39e04f -->
### 1.4 Non-goals

1. 不重構 W1、不重跑 W0、不重簽 W1 同 scope。
2. 不提前物化 W3／W4 控制包、Challenge 全量或 FAR 全產品。
3. 不建 EffectRegistry／Issuer／Queue／Dispatcher／第二 Harness／Approval 平台。
4. 不以 `permission=true`、ECP 意圖、scope 欄、Guide advice、FAR advice 當 Grant。
5. 不以 `git revert` 作 OPS recovery；不以 CLI exit 0 當世界已達。
6. 不把 G4 synthetic、SQS、W0 44 receipts、W1 79 tests 當 W2 admitted effect 或 W2 原案 PASS。
7. 不將 FHS 1011／576／435／485 全量、W3/W4 或 Publisher release 當 W2 前置。
8. 不發布、不 commit／push、不執行產品 `codex exec`、不改 Downloads 原件或歷史封存。

---

<!-- source: 00_W2_PI_PD.md:252-253 sha256=386d52922af9b87c51741bddd2c388cc91c4829297d2ad13fb537bbd5c1c9c49 -->
## 2｜三 SPEC

<!-- source: 00_W2_PI_PD.md:319-320 sha256=2b07fbaedf760dfaa603410480f8a876c49bb166b8e1ad4b6fdb4e8094516291 -->
## 3｜原義務承接（U／Child／NEG／Exception／ACC）

<!-- source: 00_W2_PI_PD.md:390-395 sha256=43664b8520777cd55feeb213f265faf10eeb29faa9b7e7e8d022bcdd1ed26f6f -->
### 3.3 6+6 ACC 對位

W2-A01..06 見 §2.1；W2-CODEX-01..06 見 §1.3。兩組在 `03` 有逐項 expected predicate 與 NEG；在本檔有 owner/WP/Case 掛點。任何一組不得以另一組抵銷。

---

<!-- source: 00_W2_PI_PD.md:396-397 sha256=7bf6f28ed2ddb5d4d30eabe5dd3f6f496de4d39e7e41b9102e43d78ced27726a -->
## 4｜13＋3 前件（唯一義務索引）
