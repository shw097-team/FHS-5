# FHS-5 W1 B0/B1 — requalified session handoff

## 本輪真值

- B0：`PARTIAL_SCOPED_GOVERNANCE_HOLD`；prior `SCOPED_B0_QUALIFIED` 已被 `B0-REQUAL-20261202-01` 撤回。
- Hard blocker：PH-D03 要求真 distinct principal／ACL；本環境只有 process separation＋OS share-mode，不能替代。
- B1：合同仍 adopted；`V_existing 3` 與 5-op admission 為 provisional；若 V_existing 不成立，B1_min 86。
- AsBuilt：`GOV-ASBUILT-20261202-01` 已交付，PH-D03 原文保留、不降低。

## 本輪補強

- R3-01：W0 PRIMARY 34 manifest／36 physical／27 pack／13 sources；stale receipt `AUTHOR_REVIEW_PARTIAL`。
- HOST-01：served `5a0c…`／readback `a996…`／clause `a91a…` 分欄。
- B1：`B1/check/b1_probes.py`（R3-02／R3-04 PASS）、`b1_ecp_review.py`（63 ECP 逐 ID）、`b1_preflight.py`（19/19）。
- 5 admitted ops 保持 5；R3-02／R3-04 是 `IMPLEMENTED_NOT_ADMITTED`。
- OS integrity probe：Medium producer read/write/delete；Low consumer read only；不是 ACL principal。
- RVI reconciliation：7 GPT_WORK PH02、2 outside-R N/A；未覆寫 adopted RVI。

## Resume

1. Owner 對 PH-D03 applicability proposal 作最終裁決；或提供 protected-effect 真 distinct principal／ACL 環境。
2. 對 affected governance predicates 重跑；不要重跑 r6 全量。
3. B1 逐 op 執行 63 ECP／2 cases；先綁 entry，再准入。
4. 不改 r6 payload、Oracle、Z1／Z2、LastGood。

## 不宣

`SCOPED_B0_QUALIFIED`、W1 全波、PH01 完成、其他 Host、W2 effect、S5、W3／W4、Release、external independent。
