# FHS-5_PLP_PH01_W1_B0 r4 final delivery

run: b0-r4-20261201T0440Z
prior payloads kept: r2 654d76d2... (77), r3 176f6b02... (35)

This round:
  T1  B1 reader v2: 130 atoms, 90 applicable, V_B0 15, remaining 75,
      five set-algebra counter-tests + tamper refusal
  T2  named-operation seven stages (W1-D2 / W1-API-01 / clause 6.3),
      two product paths (Native direct vs Guide/Bridge), controls separate
  T3  verified reuse incl. Q4 derived-bytes reproduction, HOST-01
      supplemental realization, W0 hard-dependency audit
  T4  qualification split: technical PARTIAL_SCOPED, independent NOT_ADMITTED,
      B1 plan admitted with conditional construction

Verify:
  python -B B0/check/b0_b1_readback.py read --payload-root B0_PAYLOAD

Not claimed: W1 full wave, MVP, Checkpoint A, W2 effect, Release.
