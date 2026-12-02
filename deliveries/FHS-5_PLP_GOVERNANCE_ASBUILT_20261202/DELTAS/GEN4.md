# GEN4 受影 AsBuilt delta

來源：`FHS-5_GEN4_重構方案_r2.md` `6e58407b8e53042c1c5ee2308f92d98c2eb0b27f76992b0c557fb6f3e34c0edd`

只 supersede 下表受影句；其餘 GEN4 正文、PC07／PC08／PC10、§14.4／§14.5 保留原 bytes。

**安全不降低：** 原政策要求 distinct principal／ACL／SoD 者，仍須真 principal；process separation／share-mode 不替代。只有原政策允許功能分責的範圍，才可用分離 process＋獨立 assertion 成立。

| 位置 | 現文摘要 | 最小替代 | 保留 |
|---|---|---|---|
| §04.2 L205（PH-D03） | 要求不同 principal，明言不以 process 分離替代 | 「維持 PH-D03 必要 principal 隔離；process separation 只在原政策允許的功能分責範圍成立，不替代 ACL／principal／SoD。」 | PH-D03、D05／06／08、原安全 veto |
| PC06 L231 | Checker ≠ Consumer ≠ Release | 「Checker／Consumer 依原政策：要求 distinct principal 者仍須 distinct；僅原政策允許時，才以分離 process、獨立 assertion、Fresh Consumer 成立。同一 producer 不得自簽。」 | PC06 其餘欄、五維、四前一後 |
| §14.2 L706 | 獨立接受／分立驗收 | 「接受依原政策與凍結判準；Owner 條件式接受不降低 principal／ACL／SoD；未成立維持 PARTIAL／HOLD。」 | 原五維 AND、原 claim ladder |
| §18.4 L890 | 以獨立接受作完整出口 | 「完整出口以同候選真證據、C/H、LastGood、per-op 准入成立；原政策要求的 independent principal 仍須真 principal。」 | 原 B0／B1 分帳、W2／S5／Release 邊界 |

## 不改

- PC07（技術準備先於 grant）、PC08（外部 trust／recovery）、PC10（跨 session budget）。
- §14.4 P0 回溯、§14.5 合併 manifest。
- 原 PH-D03／05／06／08 的必要安全、真 effect、Release、DMP。
