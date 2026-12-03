# 03｜B1 START

1. Read `00`/`01`/`02` and `RVI.json`; verify the external B1 adoption pin.
2. Do not treat B1_min count as a grant. Each operation needs its own preflight.
3. The first admitted operation is `W1-O1/W1-HOST-01`; run it and read back raw.
4. Do not execute W2 protected effect, S5, W3/W4, or Release.
