# PH-D03 ORSP 受影 delta（adopted）

`PH-D03-ADOPT-20261202-01` · authority `OWNER-AUTH-20261202-01`

## 裁決

- 非保護 B0 的 READ／DRAFT／隔離可逆工程及受界核證：以符合原政策的 Windows mandatory integrity、Native sandbox、observer、no-forbidden、recovery 成立；不一律要求額外 distinct principal。
- 原政策確實要求 distinct principal／ACL 時，仍須真實成立。
- 未授 protected effect 維持 HOLD；不與 OPS-POST-03、歷史 finding、protected effect、Release 混為同類授權。

## 作用面

| 類別 | 必要安全 | 本期狀態 |
|---|---|---|
| B0 non-protected READ／DRAFT／isolated test | OS mandatory integrity + observer + no-forbidden + recovery | PASS（`OS_INTEGRITY_PROBE.json`） |
| protected effect（OPS-POST-03、CR_OPEN、W2-05/06、S5、Release） | real distinct principal／ACL + exact ISSUED grant | HOLD |

## 保留

- PH-D03 原文、PC06/PC08、OPS-POST-03、protected-effect authority。
- 不宣 ACL principal isolation；Medium/Low integrity 不冒充 distinct human。
- r6 payload、Oracle、Z1/Z2、LastGood 不變。
