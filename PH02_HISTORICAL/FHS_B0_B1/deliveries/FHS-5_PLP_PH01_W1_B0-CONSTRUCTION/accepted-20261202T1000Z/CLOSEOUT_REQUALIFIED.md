# B0/B1 requalified closeout (2026-12-02)

## 真值

- B0：`PARTIAL_SCOPED_GOVERNANCE_HOLD`；prior `SCOPED_B0_QUALIFIED` 由 `B0-REQUAL-20261202-01` 撤回。
- Hard blocker：PH-D03 要求真 distinct principal／ACL；本環境只有 process separation＋OS share-mode，不能替代。
- B1：`B1MP-ADOPT-20261202-R1` 合同保留；5-op admission `PROVISIONAL_PENDING_B0_REQUALIFICATION`；R3-02／R3-04 為 `IMPLEMENTED_NOT_ADMITTED`。
- AsBuilt：`GOV-ASBUILT-20261202-01` 已交付，PH-D03 原文保留、不降低。

## 本輪補強

| 項 | 結果 |
|---|---|
| R3-01 | W0 PRIMARY 34 manifest／36 physical／27 pack／13 sources；stale receipt `AUTHOR_REVIEW_PARTIAL` |
| HOST-01 | served `5a0c…`／readback `a996…`／clause `a91a…` 分欄；Installed 為 local entry N/A，非 Host PASS |
| API-01 | clause 321–335／text `a91a…`／context `8b47…`／zero write；**18 項 NEG suite PASS**（junction 真建立並被 PATH_OUTSIDE_ROOT 拒） |
| B1 entries | `B1/check/b1_probes.py`、`b1_ecp_review.py`、`b1_preflight.py`；@2 `run_cases_nf` 已標無效 |
| B1 preflight | 19/19 PASS；5 admitted、2 implemented-pending |
| ECP | 63 逐 ID binding：2 executable-bound、34 review-bound、25 hold、2 named hold |
| Trust boundary | Frozen Oracle／acceptance／Checker 的 Maker mutation 皆被 pin/SEAL 偵測；非 ACL |

## 仍未成立

1. PH-D03 真 principal／ACL／SoD。
2. PH-D03 applicability 的最終 Owner 裁決：非保護 B0 以 OS integrity 成立，protected effect 仍須 distinct principal。
3. 63 ECP 的逐義執行（目前只有 binding，不是全量 PASS）。
4. W2 protected effect／S5／W3／W4／Release。

## 不宣

`SCOPED_B0_QUALIFIED`、W1 全波、PH01 完成、其他 Host、W2 effect、S5、Release、external independent。
