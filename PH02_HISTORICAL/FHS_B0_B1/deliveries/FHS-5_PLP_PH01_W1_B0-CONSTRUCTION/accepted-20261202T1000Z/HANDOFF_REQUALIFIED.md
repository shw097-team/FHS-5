# B0/B1 requalified handoff

## 讀取順序

1. `B0_REQUALIFICATION_20261202.json`（現行 B0 真值）
2. `C_H_REQUALIFIED.json`
3. `R3_01_W0_PRIMARY.json`、`HOST01_FIELDS.json`、`PORTABLE_PINS.json`
4. `../FHS-5_PLP_PH01_W1_B1-MP/r1-adopted-20261202/`（合同、RVI、PENDING_ADMISSION、preflight）
5. `../../FHS-5_PLP_GOVERNANCE_ASBUILT_20261202/GOVERNANCE_ASBUILT.md`

## B1 入口

```powershell
python -B B1\check\b1_probes.py --z1 <Z1> --worktree <R> --out R\B1_WORK\<run>
python -B B1\check\b1_ecp_review.py --b1 <candidate> --z1 <Z1> --matrix <closure_matrix> --out R\B1_WORK\ECP_BINDING.json
python -B B1\check\b1_preflight.py --worktree <R> --z1 <Z1> --z2 <Z2> --r1 <r1> --accepted <accepted> --out R\B1_WORK\preflight
```

## Resume

- Owner 提供真 distinct principal／ACL 環境，或正式採納不降低 PH-D03 的政策變更。
- 重跑 affected governance predicates；不要重跑 r6 全量。
- B1 逐 op 執行 63 ECP／2 cases；先綁 entry，再准入。
- 不改 r6 payload、Oracle、Z1／Z2、LastGood。

## 不宣

`SCOPED_B0_QUALIFIED`、W1 全波、PH01 完成、其他 Host、W2 effect、S5、W3/W4、Release、external independent。
