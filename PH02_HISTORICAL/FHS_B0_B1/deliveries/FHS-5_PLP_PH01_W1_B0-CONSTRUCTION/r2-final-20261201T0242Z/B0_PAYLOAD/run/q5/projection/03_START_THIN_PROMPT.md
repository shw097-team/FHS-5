# 03｜START_THIN_PROMPT — B0 下一輪施工

`FHS5-PLP/PH01/W1/B0-MP` · `r2-adopted-20261130` · `ADOPTED_PRIMARY_FOR_B0_CONSTRUCTION`

本檔是下一輪具權 CODEX Native 的啟動入口，不是新審計、不是再求文件採納、不是產品 PASS。B0 文件採納已由本輪 Human Owner 明示授權完成；下一輪直接施工。

## READ（只讀這四檔）

1. `00_ORSP_INDEX.md`：active C1–C8、原 ID／source span、W0 pins、七鍵 WO、分母、硬不變量、UNBOUND。
2. `01_RECP.md`：O-A..O-G、**§6.1 B0-BUILD-01..07**、effect／write-set／preimage／timeout／UNKNOWN／recovery／PC10。
3. `02_OVQP.md`：A frozen expected／Oracle／Case／observer／NEG；B realization；C actual 只能真跑後填。
4. `04_SOURCE_MANIFEST.json`：前四檔 bytes／SHA、43 source refs、22 assets、25 WO、adoption、compatibility。

不要重讀全 W1M／全 67／13／118；需要原 clause 時按 00 的 exact span 回 `S`／`R`／`Z1`／`Z2`。

## ROOTS／IDENTITY

- `S`＝`C:\Users\user\Downloads\FHS-5`
- `R`＝`C:\Projects\Agent_Workspace\FHS-5_Workspace`
- `W`＝`R\worktrees\g3-20261127`（`HEAD=f9a2a87b…`、`tree=06655eae…`、branch `codex/w0-w2-g3-native-20261127`）
- Repo＝`https://github.com/shw097-team/FHS-5`；`origin/main=c2d8084…`
- Z1＝`R\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY\FHS-5_PLP_W1_NATIVE_FIRST`（`05=f00b…`）
- Z2＝同層 `FHS-5_PLP_W2_NATIVE_FIRST`（`05=7bdc…`）
- 本包＝`R\deliveries\FHS-5_PLP_PH01_W1_B0-MP\r2-adopted-20261130\FHS-5_PLP_PH01_W1_B0-MP`

每次 actual identity 一次：核 HEAD／tree／branch／dirty／untracked、ACL、principal、policy epoch、Z1/Z2 05 SHA、本包 04 SHA。未取得即 `UNBOUND`；不改他人 dirty。

## FIRST OPERATION（按 C 選）

### 可直接跑（C2／C1 selector）

```python
# 只讀；不寫 canonical
import g3pack
p = g3pack.load_pack(Z1)
g3pack.verify_pack(Z1, "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc")
g3pack.select_work_order(p, project_id="FHS-5_PLP", subject_id="FHS-5_PLP/W1",
    scope="W1-NF-01", profile="GENERIC_CODEX_NATIVE_FIRST", wave="W1",
    operation_id="W1-D2", case_id="W1-API-01")

import tpm_contracts_nf as t
c = t.build_contracts(Z1, {"project_id":"FHS-5_PLP","subject_id":"FHS-5_PLP/W1",
    "scope":"W1-NF-01","wave_id":"W1","batch_id":"FHS-5/W1","work_id":"<B0 run_id>"})
r = t.review(c, Z1)
```

`batch_id` 必須是 `FHS-5/W1`（Z2 用 `FHS-5/W2`）；`B0` 不是 `batch_id`。`review` 實際輸出 `wrote_bytes=0`、`findings`、`change_cone`，沒有 `subject_write_set`／`tracegraph`；TraceGraph 由 B0-BUILD-06 補。

### 必須先建（C3／C4／C5／C8）

現行 `bridge_nf`／`guide_nf`／`nf_reader`／`w1_consumer` 對 Z1 `FHS5.PLP.W1.SourceManifest@2` 及本包 `@1` 都回 `SCHEMA_UNSUPPORTED`；不要降 guard、不要改原 reader 的 schema 門檻。先按 `01 §6.1` 建：

1. `B0-BUILD-01 b0_g3_consumer.py`（C1/C8）：`g3pack` 讀 @2，輸出 `w1_consumer` 同義 receipt。
2. `B0-BUILD-02 b0_g3_bridge.py`（C3/C4）：`g3pack` texts＋`body_resolver.parse_clauses` 實作四 API；完整 clause／parent／child／NEG／Exception／span；`read_only=true`、`wrote_bytes=0`。
3. `B0-BUILD-03 b0_b0mp_projection.py`（C5）：把本包 04 映射成 legacy-compatible view；只寫 scratch；不改 ABI。
4. `B0-BUILD-04 b0_case_consumer.py`（C8）：由 02_OVQP 讀 11 案；W2 用 `--scope W2-NF-01`，只 READ／DRAFT。
5. `B0-BUILD-05 b0_guide_verifier.py`（C4）：兩期真 receipt；拒絕 `None`／caller bool／單期／foreign；回 `verified=true` 才可 PARK 候選。

所有產物寫 `R\B0_WORK\r2-<run_id>\`；不得寫 `S`／`Z1`／`Z2`／本包 04；不得把 adapter 冒充原 reader。

## EXECUTE

- C1：W0 `w1_min_consume.py` 真 parse／use／readback；Z1 source identity 用 `g3pack.verify_pack`；錯 pin／scope／partial typed 拒。
- C2：Z1／Z2 兩真包；三 SPEC／四契約／五 views；Reviewer 真 Finding（植入缺 B／錯 bytes 的受控副本）；no-write 用 `wrote_bytes=0`＋前後 hash。
- C3：四 API 同入口；`W1-API-01` 完整 body／span；三 identity；rendered context 被真 consumer 用。
- C4：`PACKAGE_FIRST`／`CONTEXT_AUGMENTED`、`ThinStart`／`ThinResume`；九鍵；真兩期＋B0-BUILD-05 verifier；`permission_state=NONE_GRANTED`。
- C5：舊六檔對新 3+2 shadow；同 source／subject／scope／consumer；逐欄 crosswalk；old LastGood fresh rollback；S5 switch 另權。
- C6–C8：只取實際切片必要 Host／安全／fresh consumer／W2 minimal READ；W2 不做 protected effect。

每個 predicate：同入口、同 candidate／Oracle／fixture／scope；negative 單變量；POS 先有合法正控；真 raw／digest／scope echo／consumer readback；不以 count／ACK／exit0／hash-only 冒 PASS。

## PC10

`failure key = subject/scope/original_contract/predicate/root_cause/host/op`。同根因跨 session 最多 2 次有新材料的實質修補；歷史計入；暫態 read retry ≤1；UNKNOWN 先 reconcile；無 delta PARK／STOP_SCOPED；只停受影。

## DELIVER

- B0 actual C/H：identity／authority、argv／cwd／version／exit／effect、D3 expected／observed／raw／observer、Checker／Consumer、POS／NEG／control、changeset。
- LastGood／rollback readback；已證／未證／remaining／owner／next／resume。
- fresh B1 讀 B0 immutable payload 的 receipt／readback；B1 集合按 `B1_minimum=(R−V_existing−V_B0)∪I`，不預造。
- 如實 PARTIAL；不宣 W1 全波／PH01 MVP／Checkpoint A／W2 effect／Release；不假造 B1 actual。

## STOP

- source pin／scope／manifest 不符 → 停該 operation。
- `SCHEMA_UNSUPPORTED` → 停該 C3／C4／C5／C8，先建對應 B0-BUILD；不降 guard。
- path／secret／ACL／SoD 未證 → 停該 effect。
- Host 未觀測 → 停該 Host claim。
- W2 無 ISSUED → 只 READ／DRAFT。
- 同根因 2 次無新資料 → DMP／Owner。

## DO NOT

- 不要重跑本輪文件審計、不要重新要求 B0 文件採納。
- 不要把本包 04 直接餵 `nf_reader`／`bridge_nf`；不要用 `SCHEMA_UNSUPPORTED` 當 PASS。
- 不要改 W0／W2／G3／Release／原 Oracle／原 05／原 policy。
- 不要以 `permit=true`、ECP、Advice、manifest 當產品 grant。
- 不要預填 B0 actual C/H、B1、Checker／Consumer receipt。
