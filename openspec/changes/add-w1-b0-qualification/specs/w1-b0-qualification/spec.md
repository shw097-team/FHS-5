# w1-b0-qualification

## ADDED Requirements

### Requirement: Read-only G3 @2 consumption

The B0 consumer SHALL read the adopted `SourceManifest@2` packs through
`g3pack`, verify the manifest pin and every asset digest, and emit a receipt
with subject, scope, action, target, used fields, consumed digest and a
verified readback.

#### Scenario: real pack

- **WHEN** the consumer reads Z1 at `f00b4ee9...`
- **THEN** it reports 5 files, 26 assets, 13 cases, 13 work orders and a
  readback whose bytes re-hash to the recorded consumed digest

#### Scenario: wrong pin

- **WHEN** the expected manifest digest differs from the pack
- **THEN** the consumer rejects with `SOURCE_INTEGRITY_FAILED`

### Requirement: Full-body Bridge facade

The Bridge SHALL expose inspect, explain, render and compare on one entry and
SHALL return full clause text with a byte-pinned span, parent chain, children,
negatives and exceptions.

#### Scenario: path escape

- **WHEN** a relative path contains `..`, a drive, UNC, ADS, backslash or a
  junction/reparse component
- **THEN** the facade rejects with `PATH_OUTSIDE_ROOT` before reading

#### Scenario: heading only

- **WHEN** a clause has a heading but no body
- **THEN** resolution fails with `BODY_RESOLVER_UNBOUND`

### Requirement: Verified nine-key pair

The Guide wrapper SHALL reject a missing verifier, a caller boolean, a single
period, a missing key and a foreign subject/scope, and SHALL report
`PARK_NO_DELTA` only as a candidate when both periods are independently
produced records with re-verified evidence.

#### Scenario: two true periods, no change

- **WHEN** both periods carry all nine keys from real producers and the same
  subject/scope
- **THEN** the state is `PARK_NO_DELTA` with `candidate=true`

#### Scenario: caller boolean

- **WHEN** a period sets `caller_verified=true` without a verifier receipt
- **THEN** the state is `DELTA_UNVERIFIED`

### Requirement: Shadow projection, not ABI switch

The B0-MP projection SHALL be written to scratch only, SHALL be readable by
`nf_reader.inspect_generic`, and SHALL leave the original manifest and the
product ABI unchanged.

#### Scenario: parity

- **WHEN** the nine copied cases are compared field by field
- **THEN** kind, first-fail token, fixture digest and oracle digest match the
  old pack with zero failures

### Requirement: Frozen evidence and fresh B1 read

The B0 delivery SHALL freeze its payload before any final receipt exists, and
a fresh process SHALL verify every member digest and consume the recorded
results to construct the B1 remaining plan.

#### Scenario: tampered member

- **WHEN** a payload member byte differs from the manifest
- **THEN** the readback reports a digest failure and `readback_ok=false`
