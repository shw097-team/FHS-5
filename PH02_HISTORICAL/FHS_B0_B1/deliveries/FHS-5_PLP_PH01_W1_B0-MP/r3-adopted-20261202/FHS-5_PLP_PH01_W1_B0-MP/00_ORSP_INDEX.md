# 00｜ORSP_INDEX — FHS-5_PLP_PH01_W1_B0-MP r3

`FHS5-PLP/PH01/W1/B0-MP` · `r3-adopted-20261202` · `ADOPTED_PRIMARY_FOR_B0_CLOSEOUT`

## 1｜身份與法位

| 欄 | 值 |
|---|---|
| 上位 | GEN4 ADR → PH01 → W0-MP → W1M GEN4-r2 → B0-MP r2-adopted-20261130 |
| 本件 | r2 的受影差額修訂；非第四 Pack、非第二主用包 |
| 採納 | `B0MP-ADOPT-20261202-R3`；authority `OWNER-AUTH-20261202-01` |
| Owner 核准 | 直接 Owner 訊息 2026-12-02：確認 authority、PH-D adoption、B0 acceptance、B1 r1 與首批 per-op |
| PH-D | `PH-D-ADOPT-20261202-01`：D01／02／04／07 受界採納；D03／05／06／08 保原 |
| 施工 actual | `r6-final-20261202T0355Z` / `e915c72` / payload `fcfbc9d5c263e5cbeb56a3a1c97dddc88c5ab5b9f5e5fe034d2a120413833bca` |
| B0-MP r2 04 | `d4b62b16bc2dded2dadaf2028376c90727e00a479d2ce545beb2d23f2d418fdd` |
| Z1／Z2 | `f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc`／`7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0` |

本件只 supersede 原 ORSP §5／§9／§11 的當期 active set 及 §5 的權責安排。未受影的 D1、D2、D3、Child／NEG／Exception、Source、Oracle、authority、scope、安全與歷史分母全部保留；未受影段落以 r2 的 exact bytes 引用，不重抄。

## 2｜當期 active set（C1–C8）

| C | 必要輸出 | 本輪證據 |
|---|---|---|
| C1 | 原真 W0／P8 scope 與 W1 identity 真可信消費 | r2 Q1 reused；`run/q1`；44 checklist readback |
| C2 | 兩個真 pack、三 SPEC／四契約／五 views、Reviewer 真 Finding、雙向 trace | r2 Q2 reused；`run/q2` |
| C3 | 四 API 完整 Clause／Parent／Child／NEG／Exception／span、三 identity、真使用 | r6 c3 加上本輪 fresh consumer 四 API raw |
| C4 | 兩模式／雙觸點／四函式、真兩期九鍵、真 verifier、non-grant | r2 Q4 reused；Q4 byte reproduction |
| C5 | 原六檔、必要 shadow parity、原 LastGood 真 rollback／readback | r2 Q5 reused；不改 S5 |
| C6 | 核定 CODEX Host 七階段、真 child FirstFail、第二包 served／consumed | r6 c6；本輪 HOST-01 fresh consume |
| C7 | 真 OFF／ON、必要安全、可逆操作、no-forbidden | r6 c7；本輪 security probe（OS share-mode、path、strict JSON、heading-only、untrusted data） |
| C8 | 每 active D3 真 fresh consumer、C/H、LastGood、B1 接收、W2 minimal READ | 本輪 consumer／checker；r6 c8 W2 READ |

## 3｜PH02 與其他波次（不是 PASS、不是 N/A）

- **PH02（受界後置）**：其他 Host 完整適配（ChatGPT／Hermes 各 7 格、9 child）、W1-HERMES-01、OPS-CON-01/03、OPS-POST-04、W1-ACC A03（Host 七階段）、W1-FUO P06（Host）、15 檔 projection、全量雙 ABI、非必要 Legacy／Fabric／SBL／HGK／PIPD／Registry／Reader 擴展。
- **其他原波**：W2 protected effect、W0 H01/02/03/08、W3、W4、S5。
- 每個後置列保留 original ID、meaning、owner、entry、restore 條件與 rollback；不得把 PH02 當 PASS 或 N/A。

## 4｜權責與接受（受影修訂）

本案為單一 Human Owner；Case Owner／Checker／Consumer／Publisher 是功能權責，不預設新增自然人。Owner 以 `OWNER-AUTH-20261202-01` 委派：

- Case Owner 逐原 expected 核 realization sufficiency；
- Checker 以分離 process 及獨立 assertion code 核凍結候選，不得只讀 producer 的 verdict；
- Fresh Consumer 以新 process 真 parse／use／readback；
- Owner 在全部適用必要條件成立後形成接受。

Checker／Consumer 不得宣稱 distinct human principal；接受收據必須明示 `functional / process-separated`。未具備上述證據前維持 `PARTIAL_SCOPED`。

## 5｜Claim ceiling

- 可宣：`SCOPED_B0_QUALIFIED`（僅在 acceptance receipt 成立後）、B0 受界完成、C/H、LastGood。
- 不宣：W1 全波、PH01 MVP 完成、其他 Host PASS、W2 protected effect、S5、W3／W4、Release、external independent acceptance。

## 6｜Base 引用

- r2 `00_ORSP_INDEX.md` `6dfce39570f96dedcd219526778cfbcbed3a41ab7255131c36bf2d204ebb29dd`
- r2 `01_RECP.md` `b567cf4be3813a09dac4830163657b4d54bc1d5900ce070bc05034f9a31d9924`
- r2 `02_OVQP.md` `cf5959bbd183187508d57d3711805b347b799cd8e90b1cdf34a749f9aff1198d`
- r2 `04_SOURCE_MANIFEST.json` `d4b62b16bc2dded2dadaf2028376c90727e00a479d2ce545beb2d23f2d418fdd`
