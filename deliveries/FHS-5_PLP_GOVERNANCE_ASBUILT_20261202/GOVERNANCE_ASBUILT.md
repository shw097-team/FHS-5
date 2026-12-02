# FHS-5 共用治理 AsBuilt（2026-12-02）

`GOV-ASBUILT-20261202-01` · authority `OWNER-AUTH-20261202-01` · PH-D `PH-D-ADOPT-20261202-01`

本檔是本案共用治理的**單一真源**。上游 GEN4／ADR／PH01／W0-MP／W1M／B0-MP／B1-MP 只引用本檔的受影條款，不複製整套規格。

## G-01 單一 Owner

本案只有一位 Human Owner。Owner 可在實際權限內委派 Case Owner／Checker／Consumer／Publisher 等功能權責；功能角色不預設新增自然人，也不因欄位空白自動變成人工阻斷。

## G-02 功能分立

Checker 與 Consumer 以**分離 process、獨立 assertion code、Fresh Consumer** 成立功能分立；不得以同一個 producer 的自報 PASS 代替。

- 不宣稱 distinct human principal，除非原域明確要求法人／自然人 principal。
- Checker 不得只讀 producer 的 verdict；必須以原 expected／Oracle／raw 重算。
- Consumer 必須真 parse／use／readback，不得以 hash-only 或 ACK 代替。

## G-03 條件式接受

Owner 可預先授權在凍結判準成立時形成接受。接受只在以下全部成立時有效：

1. 同候選、exact pins、原 Oracle／fixture 未改；
2. 適用的 POS／NEG／SEC／EDGE 有真 raw；
3. Checker 與 Fresh Consumer 證據成立；
4. 無 forbidden effect、無自簽、無 observed-to-expected 反寫；
5. C/H 與外置 seal 一致。

不得自改判準、自授權或偽造獨立。未成立時維持原 PARTIAL／HOLD。

## G-04 Fresh Consumer

Fresh Consumer 是新 process，讀 verified bytes，記錄 action／target／used fields／digest／scope echo／time；不得重用 producer 的 readback 或只做 hash 比對。

## G-05 Per-op 准入

B1 以 operation 為單位准入，至少具備：

- entry／version／argv；
- 原 expected／Oracle／fixture；
- authority／scope；
- preflight；
- WriteSet；
- recovery／rollback；
- 真 POS／必要 NEG raw。

不得以文件採納、smoke、count 或通用 Case runner 冒充逐義准入。protected effect 仍須原 exact grant（ISSUED／epoch／expiry／revoke）。第一批之外的 atom 保持具名 NEXT／HOLD。

## G-06 PH02 與後波

PH02 是受界後置，不是 PASS、不是 N/A。每一列保留 original ID、meaning、owner、entry、restore 條件與 rollback。其他原波（W2 effect、W0 HOLD、W3、W4、S5、Release）回原 Owner／原 Grant，不因 B0/B1 結案而消失。

## G-07 有限收斂與例外停權

- PC10 failure key＝subject／scope／contract／case／predicate／root-cause class／host／op。
- 同根因跨 session 最多兩次具新材料的實質 patch；暫態 read 至多一次。
- UNKNOWN 先 reconcile；無安全 readback 不 retry；無 delta PARK；超限或真 veto STOP_SCOPED。
- 例外只停 affected operation／predicate；不阻斷不相依的合法工作。
- DMP／commit／revision／session／tool 不重置額度。

## G-08 AsBuilt 與 To-Be

只把本輪已實證的能力標為 **AsBuilt**；未證設計維持 **To-Be／HOLD**。

- AsBuilt：PH01 value baseline restored (`deliveries/FHS-5_PLP_PH01_PLP_RESTORE_20261202`); Generic-only is an implementation replacement, not value removal. Native equivalence matrix shows TPM/Reviewer, Bridge/Context, Guide, Challenge, FAR, security have native/mature carriers.
- PH02_HISTORICAL：`PH02_HISTORICAL/PH01_GENERIC_SPIKE` synthetic spike, old FHS B0/B1, g3pack/bridge/host facade/legacy reader/registry, W1 138, 63 ECP, protected effects, W2/S5/W3/W4/Release, other Host.

## G-09 上游單一真源

GEN4／ADR／PH01／W0-MP／W1M／B0-MP／B1-MP 的受影條款以本檔與 `DELTAS/` 為準；未受影條款保留原 bytes。下游只引用，不另造治理 Runtime、Registry 或第二套規格。

## G-10 Claim ceiling

本輪可宣：PH01 value baseline restored、synthetic Generic spike retired、native equivalence matrix、合法 branch 交付。

不宣 B0 qualified、B1 admission、W1 全波、PH01 完成、protected effect、S5、W3/W4、Release 或 external independent；B0 為 `BLOCKED_INPUT / PARTIAL_SCOPED`。

不宣：W1 全波完成、PH01 完成、其他 Host PASS、未授 W2 protected effect、S5、W3／W4、Release、external independent acceptance。

## 來源身份

| 文件 | raw SHA-256 |
|---|---|
| GEN4 重構方案 r2 | `6e58407b8e53042c1c5ee2308f92d98c2eb0b27f76992b0c557fb6f3e34c0edd` |
| GEN4 ADR | `235e6ac23221909dec510d46f805308856912a53c4a515fee8383710cb95b3ee` |
| PH01 | `0e075721d85b53f167cc43b58666a28684b3ec81d9e1d8855142539d4b3c9735` |
| W0-MP | `086b170b0ed2f38c45884cb9fc157b8646fead97e63393a53424b01264547d9c` |
| W1M GEN4-r2 | `c1f46c8aaa0faf9d621931b7856c300864ff1c4e7cfe6ed4fc0cd768c14d1a51` |
| B0-MP r3 | `B0MP-ADOPT-20261202-R3` |
| B1-MP r1 | `B1MP-ADOPT-20261202-R1` |
