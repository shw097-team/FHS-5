# B1-MP 接收附錄（r5 lineage）

- r5 payload manifest：`c751e76c3cb236004ffcb3fa2b224f9a68212418ff63b221485852d71b21fbda`（63 members）
- B1_READBACK：`7b7f45bc78021e3f99b062356a39ea69458bd6e98bc196691b4c36210277d444`
- R/applicable/V_B0/remaining：130／128／15／113
- Reader：v3（external pin／root／scope／claim support／ChangeCone I／8 counter-tests）
- PC10：r4 reader 修正 1 次、r5 承接；本輪無新產品 FirstFail
- 入口：`B0/check/b0_b1_readback.py read`；`B1_MP` 00–04
- 本附錄不改 r5 C/H；只補正式身份與 lineage。
