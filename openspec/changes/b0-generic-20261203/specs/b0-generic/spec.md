# b0-generic

## ADDED Requirements

### Requirement: Strict real-pack consumption

The product SHALL load the frozen Z1/Z2 packs only through a root-confined,
strict UTF-8/JSON reader and SHALL verify the manifest, every pack member,
every asset and the recorded source-set digest before use.

#### Scenario: wrong pin

- **WHEN** the caller supplies a manifest SHA that differs from the real pack
- **THEN** the product rejects with `SOURCE_INTEGRITY_FAILED`

#### Scenario: path escape

- **WHEN** a relative member path contains `..`, a drive letter, a UNC prefix
  or an alternate data stream
- **THEN** the product rejects with `PATH_OUTSIDE_ROOT`

### Requirement: Complete clause bodies

The Bridge SHALL return complete clause bodies with parent, children, NEG,
Exception and line spans, and SHALL NOT return heading-only excerpts.

#### Scenario: W1-API-01

- **WHEN** the Bridge explains `W1-API-01` or clause `6.3`
- **THEN** the result contains full text, at least one NEG, and the relevant
  span; clause `6.3` also contains an Exception.

### Requirement: Guide non-grant

The Guide SHALL produce both `PACKAGE_FIRST` and `CONTEXT_AUGMENTED` prompts
with `permission_state=NONE_GRANTED` and `work_order_issued=false`.

#### Scenario: false grant

- **WHEN** a request supplies `permission_state=GRANTED`
- **THEN** the Guide rejects with `GUIDE_NON_GRANT_VIOLATION`

### Requirement: Fresh consumer

The consumer SHALL run as a separate process, verify the context SHA and the
source-set SHA, and record parse/use/readback.

#### Scenario: cross-pack substitution

- **WHEN** a Z2 context is consumed with the Z1 source-set pin
- **THEN** the consumer rejects with `PACK_PIN_MISMATCH`

### Requirement: First B1 admission

The first B1 admission SHALL be a real remaining operation with an actual
entry, frozen expected, preflight and effect-free readback.

#### Scenario: W1-R3-02

- **WHEN** the operation receives `evidence=skill_bytes` claimed as `Loaded`
- **THEN** it returns `HOST_PENDING` and `effect_applied=false`
