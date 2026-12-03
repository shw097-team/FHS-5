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