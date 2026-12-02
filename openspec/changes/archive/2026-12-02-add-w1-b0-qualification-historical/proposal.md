# W1 B0 construction adapter and qualification

## Why

The adopted B0-MP contract (`FHS-5_PLP_PH01_W1_B0-MP@r2-adopted-20261130`)
maps the W1 active slice, but three reader families reject the adopted pack
schemas: `g3pack`/`tpm_contracts_nf` accept `SourceManifest@2`, while
`nf_reader`/`bridge_nf`/`guide_nf`/`w1_consumer` do not, and the B0-MP
`...B0MP.SourceManifest@1` is accepted by no current reader.  Without thin
adapters the C3/C4/C5/C8 work cannot start, and the Guide delta verifier can
be called with `original_verifier=None`.

## What Changes

- Add `B0/impl/b0_common.py`: identity, strict JSON, digest, containment and
  receipt primitives shared by the B0 builds.
- Add `B0/impl/b0_g3_consumer.py` (B0-BUILD-01): read `@2` packs through
  `g3pack`, emit `w1_consumer`-equivalent receipts, and consume the W0
  handoff/P8/checklist.
- Add `B0/impl/b0_g3_bridge.py` (B0-BUILD-02): the four Bridge APIs on the
  `@2` packs with full clause/parent/child/NEG/exception spans and a
  before/after pack digest on every call.
- Add `B0/impl/b0_b0mp_projection.py` (B0-BUILD-03): strict-read the B0-MP
  manifest and project it to a generic-profile scratch manifest readable by
  `nf_reader.inspect_generic`; plus an old/new parity crosswalk.
- Add `B0/impl/b0_case_consumer.py` (B0-BUILD-04): consume the 02 baseline
  and perform typed W2 READ.
- Add `B0/impl/b0_guide_verifier.py` (B0-BUILD-05): two-period nine-key
  verifier that refuses `None`, caller booleans, single periods and foreign
  subject/scope.
- Add `B0/impl/b0_trace_projection.py` (B0-BUILD-06): bidirectional
  source -> requirement -> case -> view trace.
- Add `B0/impl/b0_case_runner.py` (B0-BUILD-07): frozen predicates with
  positive controls and pre/post measurement.
- Add `B0/check/b0_harness.py` and `B0/check/b0_b1_readback.py`.

## Impact

- Affected specs: w1-b0-qualification
- Affected code: B0/impl, B0/check
- No change to Z1/Z2, the B0-MP 00-04, the original oracles, or product ABI.
- No host install, no protected effect, no release.
