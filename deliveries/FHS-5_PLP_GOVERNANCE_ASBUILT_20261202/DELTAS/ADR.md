# GEN4 ADR 受影 AsBuilt delta

來源：`FHS-5_PLP_PROG_全PROJ_GEN4重構_ADR.md` `235e6ac23221909dec510d46f805308856912a53c4a515fee8383710cb95b3ee`

只 supersede 下表受影句；PC07／PC08／PC10、§7.9.4／§7.9.5 保留原 bytes。

**安全不降低：** 原政策要求 distinct principal 者，仍須真 principal；process separation 不替代。功能分立只在原政策允許的範圍成立。

| 位置 | 現文摘要 | 最小替代 | 保留 |
|---|---|---|---|
| §7.7.2 L1329 | PH-D03 不同 principal，不以 process 分離替代 | 維持原文；補「本輪 B0 因缺真 principal／ACL，已 `CR_OPEN`／`PARTIAL_SCOPED`；不得以 share-mode 或 process 冒充。」 | PH-D03、D05／06／08 |
| PC06#5 L420 | process separation 不構成 distinct proof；原政策要求時 CR_OPEN | 保留原文；補「functional Checker／Consumer 只在原政策允許時成立；要求 distinct principal 者仍 CR_OPEN／STOP_SCOPED。」 | PC06#1-4、#6-10 |
| §5.2.6 L1002 | B1 公式只寫集合 | 加「每 op entry／expected／authority／preflight／WriteSet／recovery；Fresh Consumer；PH02 不回流；有限收斂。」 | 原 B1 公式、B0 C/H |

## 不改

- PC07（grant 前件）、PC08（外部 trust／recovery）、PC10（budget）。
- §7.9.4 成熟替換、§7.9.5 A/B 回寫。
