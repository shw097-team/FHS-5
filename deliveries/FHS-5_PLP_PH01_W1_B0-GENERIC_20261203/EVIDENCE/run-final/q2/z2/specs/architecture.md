# Architecture SPEC

- subject_id: `FHS-5_PLP/W2`
- scope: `W2-NF-01`
- profile: `GENERIC_CODEX_NATIVE_FIRST`
- manifest_sha256: `7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0`
- source_set_sha256: `baba9dd3b36fa6be47545220e71d7f1cbd9ff4abd5b85191d79c714f3c1c021f`
- manifest_identity_sha256: `e47e825e99ffec07496f570523eeed0f856f75349e6815c81e47fb28b8449134`

<!-- source: 00_W2_PI_PD.md:434-435 sha256=b2e33437236b816b98eac3a1ee814d466c3cf88a83d421a540d85990413bf97e -->
## 5｜六 WP、typed DAG 與責任

<!-- source: 00_W2_PI_PD.md:496-497 sha256=075191242dccca8809e3d622879de64a89ec587e46efaf084c2591c419e90bfb -->
## 6｜J1～J3 與七 Seam 的可執行規則

<!-- source: 00_W2_PI_PD.md:553-571 sha256=a4e4417c271ec2bdc53755d0afe2babb04e9f99321187690d09e7cd80e6d9c28 -->
### 6.3 J3 有效反證、OFF、最終獨立覆核

1. **POS/NEG 語義**：POS 必須所有 applicable predicate 真 observed＋identity valid；NEG 必須實際拒絕符合 expected＋no protected effect；錯誤 token、exit 0 未 readback、非空 dict 都不算 PASS。
2. **OFF**：同一 W2 真合法任務（優先 OPS-A 輸出／回復或 DEV-A patch/retest）、相同 frozen requirements/input/candidate/preimage/oracle、隔離 ON/OFF roots；ON 真 call applicable TPM/Guide/Bridge；OFF Native direct 不依 optional products/Legacy；需 process imports/resolution/argv/exit/semantic readback/restore；cold isolation 用真 import/call block＋positive control＋negative double-failure；空 env flag 不算。
3. **PASS 合取**：雙方 exit/semantic expected 真成功、同 stable full applicable projection、所有 blocker/positive control 成立、forbidden leaks=0、同 preimage/recovery/無越界。不同 run id/time/path 可正規化，但保 raw。
4. **最終 Checker**：對最終 W2 candidate 與受影 W1 producer patch 凍結五 pin、測試原始資料、分立 session/worktree；前輪 Checker `806dea5d…` 不能當最新 `e28d9590…` 的 independent；Checker verdict 與 W3 Consumer receipt 分開。

**J3-T01..06**：

| ID | 類型 | 最小檢查 | Expected |
|---|---|---|---|
| J3-T01 | NEG | POS 錯 expected／nonempty；NEG 未拒／wrong token；exit0 但語義錯 | 對應 FAIL；不升 PASS |
| J3-T02 | SEC/OFF | 同一真任務 ON/OFF＋雙敗拒＋leak 正控＋cold isolation | 雙方真成功；forbidden=0；正控成立 |
| J3-T03 | POS | affected ECP/ACC child evidence＋frozen pins | 每 child 有對應 raw；pins 不漂移 |
| J3-T04 | POS | final independent rerun/receipt 真新 pin、無 input 修改 | Checker 分立；input 前後不變 |
| J3-T05 | POS | clean relocated receive＋evidence bytes 完整 | 可移植；bytes/SHA 完整 |
| J3-T06 | NEG | fake original oracle／old checker／raw reuse | 拒；`DELTA_UNVERIFIED`／`EVIDENCE_LAUNDERING` |

<!-- source: 00_W2_PI_PD.md:585-586 sha256=7a0ef7d1acddf94d79b89a49bcca406380d36d3746611c24df8f0f8e4af4ccdb -->
## 7｜權限、Admission 與 late bind

<!-- source: 00_W2_PI_PD.md:625-626 sha256=375efd8046a68bd91184bd995f8a533c66d57b61d13571a59180ed42119c0210 -->
## 8｜原 HOLD／CR／RQ／分母

<!-- source: 00_W2_PI_PD.md:728-743 sha256=530052e0fdb1e1002bc36983f19e543e98169f29edc454f9ea6990d44a113aa0 -->
## 9｜W2→W3／W4 欄級契約

| W2 producer | W3/W4 consumer | transform／validation | NEG／FirstFail |
|---|---|---|---|
| `WorldEffectLedger.effect_receipt` | W3 §06.4 `W2.Effect` node | typed ref/SHA/identity；無 receipt 不建 node | `W3_EVIDENCE` |
| `EffectLedger.pre/post.world_sha256` | `EC.ChallengeRequest.evidence_refs[]` | same Host/Epoch/subject/scope；WorldRaw echo | 跨 epoch `FROZEN_IDENTITY_MISMATCH` |
| `recovery.kind/ref` | `NotCovered[]` 或 recovery edge | DEV reverse／OPS host-specific 保留 | `git revert` → `RECOVERY_KIND_MISMATCH` |
| `UNKNOWN` | `NotCovered[]`＋`firstfail` | 保 pending/reconcile raw；不填 0/PASS | `UNKNOWN_RETRY_DENIED` |
| `admission.receipt_ref` | `EC.ChallengeRequest.evidence_refs[]` | 只證過去 op scope，不授 W3 Grant；null 保留 | `W2_ADMISSION` |
| 五 pin（source/candidate/evidence/oracle/case-set）＋fixture/runner refs | W3 Frozen Challenge | true raw、exact freeze、no fallback；不得改受審候選 | 缺/漂移 → 舊觀測失效 |
| original_case/Req/Child/observations/toolfit/authority/NotCovered | W4 Profile Assurance/Consumer | Generic/FHS 分帳、original IDs/count-only、license/Host fit | `PROFILE_GATE_DRIFT` |

**Writeback**：`FHS5.PLP.Wn.Writeback@local-1` 只在真 W2 candidate／raw／Owner acceptance 存在時 emit；本輪 `DEFINED_NOT_EMITTED`。不得用正文 SHA 冒 candidate。

---
