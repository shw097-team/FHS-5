# FHS-5 W1 B0/B1 — final session handoff

## 本輪結果

- PH-D03：`PH-D03-ADOPT-20261202-01`，適用性 A 正式採納。
- B0：`SCOPED_B0_QUALIFIED` / `ACCEPTED`（`B0-REINSTATE-20261202-01`）。
- B0 安全：Medium producer vs Low consumer 的 Windows mandatory-integrity 真邊界；不宣 ACL/principal。
- API-01：18 項 NEG suite PASS；junction 真建立並被 PATH_OUTSIDE_ROOT 拒。
- R3-01：W0 PRIMARY 34/36/27/13；stale receipt `AUTHOR_REVIEW_PARTIAL`。
- HOST-01：served `5a0c…`／readback `a996…`／clause `a91a…`。
- B1：`B1MP-ADOPT-20261202-R1`；RVI 101/100/1、V_B0 14、V_existing 3、I 0、**B1_min 83**；完整候選 138=83+3+35+17；PH02 35；other-wave 17。
- 首批 5 ops admitted；R3-02/R3-04 implemented-pending；81 remaining。

## 邊界

- protected effects（OPS-POST-03、CR_OPEN、W2-05/06、S5、Release）仍須 distinct principal／exact grant，HOLD。
- 63 ECP 只有 per-ID binding，不是全量 PASS。
- 不宣 W1 全波、PH01 完成、其他 Host、W2 effect、S5、W3/W4、Release、external independent。

## 下一輪

1. B1 81 atoms 逐 op 執行；先綁 entry／expected。
2. protected effects 依原 Owner/Issuer exact grant。
3. 不改 r6 payload、Oracle、Z1/Z2、LastGood。
