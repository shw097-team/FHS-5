# PH01 Generic-only handoff

## 入口

```powershell
python -B PH01_GENERIC\run_generic_e2e.py --root PH01_GENERIC --out PH01_GENERIC\run
python -B PH01_GENERIC\run_generic_b1.py --root PH01_GENERIC --out PH01_GENERIC\b1\GENERIC-002
```

## 真值

- B0 Generic：`B0-GENERIC-ACCEPT-20261202-01` / `SCOPED_B0_QUALIFIED`
- B1 Generic：`B1_min=1`；`GENERIC-002` admitted。
- 舊 FHS B0/B1：PH02_HISTORICAL，不參與 PH01 有效主路。

## 邊界

- 只用 Python stdlib；無 FHS/SBL/3LM/HGK/Fabric import。
- 無自有 Runtime/Registry/Harness；調度用 CODEX Native，規格用 OpenSpec，版本用 Git。
- protected effect、S5、W3/W4、Release 未授。
