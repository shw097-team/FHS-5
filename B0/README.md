# B0 — PH01/W1/B0 construction adapters

These tools implement the B0-BUILD-01..07 construction prerequisites of
`FHS-5_PLP_PH01_W1_B0-MP@r2-adopted-20261130`.  They are adapters, not a new
product ABI.

## Layout

```
B0/impl/b0_common.py            identity, strict JSON, digest, containment
B0/impl/b0_g3_consumer.py       B0-BUILD-01  @2 consumer + W0 consume
B0/impl/b0_g3_bridge.py         B0-BUILD-02  four APIs + full clause spans
B0/impl/b0_b0mp_projection.py   B0-BUILD-03  04 -> generic projection + parity
B0/impl/b0_case_consumer.py     B0-BUILD-04  case checklist + W2 READ
B0/impl/b0_guide_verifier.py    B0-BUILD-05  nine-key verified pair
B0/impl/b0_trace_projection.py  B0-BUILD-06  bidirectional trace
B0/impl/b0_case_runner.py       B0-BUILD-07  frozen predicates + controls
B0/check/b0_harness.py          Q1-Q8 harness
B0/check/b0_b1_readback.py      payload freeze / fresh B1 read
```

## Run

```powershell
python -B B0\check\b0_harness.py --help
python -B B0\impl\b0_g3_consumer.py --help
```

The harness needs `--run-root` (a new `R\B0_WORK\r2-<run_id>`), the B0-MP root
and digest, Z1/Z2 roots, and the S/R/W roots.  It writes only under the run
root.

## Invariants

- Read-only on canonical packs; every bridge/consumer call hashes before and
  after and fails with `SOURCE_MUTATION`.
- No schema guard is relaxed: `nf_reader` still refuses `@2`; the 04
  projection is a separate scratch manifest.
- Oracles are never rewritten; `executable=false` stays `false`.
- No grant, no host install, no protected effect, no release claim.
