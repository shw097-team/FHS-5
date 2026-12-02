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

### Requirement: Local seven-stage host ledger

The B0 host driver SHALL record Selected, Loaded, Installed, Bound, Invoked,
ActualServed and Consumed for the local CODEX entry with stage-specific
evidence, and SHALL reject skill bytes as Loaded, exit 0 as served, hash-only
as consumed, out-of-order stages and cross-host substitution.

#### Scenario: complete local chain

- **WHEN** the driver binds the bridge entry and serves rendered context bytes
- **THEN** the ledger shows seven OBSERVED_LOCAL stages and the fresh consumer
  re-hashes the same served bytes

### Requirement: OFF/ON and observer positive control

The B0 security driver SHALL show a cold-off probe with a positive control, an
environment flag rejection, an OFF gate refusal, an ON test-fixture write
confined to scratch, and a product-scope refusal. The digest observer used for
`forbidden_effect_count=0` SHALL first detect a deliberate scratch change.

#### Scenario: observer detects change

- **WHEN** a scratch file is modified after a snapshot
- **THEN** the observer reports a different digest, and reports the canonical
  packs unchanged after restore

### Requirement: Case and ECP reconciliation

The B0 closeout SHALL separate W1/W2 namespaces, explain 13 = 9 copied + 4
reference-only (9 = 7 executed + 2 realization), and account for all 67 ECP
rows as structural only with zero observed fields.

#### Scenario: no merged denominator

- **WHEN** the reconciliation matrix is produced
- **THEN** W1 13 cases, W2 material and 67 ECP rows are reported separately and
  no structural row is presented as a product PASS

### Requirement: B1 set algebra from verified bytes

The B1 reader SHALL verify the payload manifest, every member digest, the
unique member set and the results digest; SHALL parse the same bytes it hashes;
SHALL reject unknown schemas, wrong scope and wrong namespace; and SHALL
compute `B1_minimum=(R_required−V_existing−V_B0)∪I` over an explicit atom
catalog with applicability and dedup.

#### Scenario: adding a valid predicate

- **WHEN** one remaining atom receives a valid V_B0 receipt
- **THEN** the remaining set shrinks by exactly that atom

#### Scenario: invalidating evidence

- **WHEN** one V_B0 receipt is removed
- **THEN** exactly that atom returns to the remaining set

#### Scenario: empty or foreign results

- **WHEN** the results are empty, or carry a W2 scope/namespace for a W1
  payload
- **THEN** nothing is closed; the empty case returns the full applicable set
  and the foreign case is rejected with `SCOPE_MISMATCH`

### Requirement: Named-operation host chain

Bound, Invoked, ActualServed and Consumed SHALL carry the same WorkOrder,
case and clause identity, and the fresh consumer SHALL parse and re-hash the
served clause text. A failed invoke, stale served bytes or a wrong clause
digest SHALL be rejected.

#### Scenario: stale served bytes

- **WHEN** the served file changes after ActualServed
- **THEN** the consumer rejects with `SERVED_STALE`

### Requirement: Two product paths and honest controls

The Native direct path and the Guide/Bridge path SHALL resolve the same clause
with equal id, span and text digest. Each path SHALL produce its own served
bytes and run its own consumer; the OFF path SHALL NOT consume Bridge-generated
context. Each consumer SHALL decide the named clause-table row (API, response
terms, failure token) and SHALL reject a wrong API/failure pair. Cold-off
isolation and the OFF/ON gate are controls only and SHALL NOT be reported as
the product positive result.

#### Scenario: path disagreement

- **WHEN** one path returns a different line span or text digest
- **THEN** the two-path product result is not PASS

#### Scenario: wrong api/failure pair

- **WHEN** the served operation names an API that does not declare the
  requested failure token on its own clause-table row
- **THEN** the consumer rejects with `CONSUMER_UNVERIFIED`

### Requirement: Strict formal B1 readback

The formal B1 read entry SHALL require an external exact manifest pin and at
least one allowed root; SHALL read the manifest once and parse the same bytes
it hashes; SHALL resolve every member with link/reparse containment and bounded
read; and SHALL bind each V_B0 claim to the case/predicate/token evidence in the
verified member.

#### Scenario: missing pin or root

- **WHEN** the read is invoked without an exact pin or without an allowed root
- **THEN** it rejects with `MANIFEST_PIN_REQUIRED` or
  `ROOT_CONTAINMENT_REQUIRED`

#### Scenario: claim without predicate support

- **WHEN** a case claim points at a member whose case id, verdict or observed
  token does not match the atom
- **THEN** the read rejects with `CLAIM_UNSUPPORTED`

### Requirement: W2 minimal READ honesty

The W2 minimal consumer SHALL use the selected fixture's effect, child and
requirement references, record the ISSUED grant and two independent periods as
typed missing material, and SHALL NOT claim PARK or any protected effect from
fixture shapes alone.

#### Scenario: fixture shapes only

- **WHEN** only the fixture shapes are available
- **THEN** the receipt reports `effect_applied=false`, typed missing periods
  and no PARK claim

### Requirement: B0 acceptance requires owner-authorized functional evidence

The B0 closeout SHALL separate PASS, REALIZATION_PASS, REASONED_NA and
NotCovered. It SHALL remain `PARTIAL_SCOPED` until owner-authorized functional
Case Owner / Checker / Consumer evidence and an acceptance receipt exist, and
SHALL NOT self-sign `SCOPED_B0_QUALIFIED`.

#### Scenario: evidence without acceptance

- **WHEN** only the producer principal is available
- **THEN** the receipt is `NOT_ADMITTED`, the signature block is empty, and
  `SCOPED_B0_QUALIFIED` is not claimed

#### Scenario: delegated functional acceptance

- **WHEN** the Owner has adopted the functional-role delegation and the
  process-separated checker, fresh consumer and Case Owner evidence all pass
- **THEN** the acceptance receipt may be `ACCEPTED` with `SCOPED_B0_QUALIFIED`,
  and SHALL record the delegation reference and the non-human-principal limit

### Requirement: PH-D register is not adoption

The PH-D register SHALL preserve original IDs, meaning, source and recovery
preconditions; SHALL mark unadopted items `DEFER_CANDIDATE`; and SHALL NOT
defer necessary security, true effects, release or PC10/DMP.

#### Scenario: no owner decision

- **WHEN** the Owner has not adopted a PH-D item
- **THEN** the item remains `DEFER_CANDIDATE`, not N/A and not adopted

### Requirement: B1 R/V/I from adopted scope

The B1 receipt SHALL compute `B1_min=(R_required−V_existing−V_B0)∪I` from the
adopted scope, not from a fixed count. The live receipt SHALL record the
adopted PH-D01/02/04/07 result and route deferred atoms to PH02 or their
original wave.

#### Scenario: adopted scope changes R

- **WHEN** PH-D01/02/04/07 defer non-essential other-Host, Legacy/FHS carrier,
  projection and S5 atoms
- **THEN** those atoms leave the live R and are recorded as PH02 or other-wave,
  not as PASS and not as N/A

#### Scenario: live receipt after adoption

- **WHEN** the 2026-12-02 adoption is applied
- **THEN** the live receipt records 101 total / 100 applicable / 1 N/A /
  15 V_B0 identities (14 applicable) / 3 V_existing / 0 I / B1_min 83,
  with 28 PH02 and 17 other-wave atoms

#### Scenario: candidate 131 is historical

- **WHEN** the old 131 rows are compared with the live 83-atom minimum
- **THEN** the difference is explained by 28 PH02 atoms, 17 other-wave atoms and
  3 V_existing cases, with no missing or extra live atom

### Requirement: 12 ACC double-view crosswalk

The crosswalk SHALL preserve M1 `W1-ACC-01..12` and Z1 `W1-A01..06` +
`W1-CODEX-01..06` as two views of the same 12 items, SHALL NOT synthesize 24
atoms, and SHALL show each item's B0 disposition and B1 remaining slice.

#### Scenario: no 24-atom denominator

- **WHEN** the crosswalk is read
- **THEN** it reports 12 M1 ACC, 12 Z1 names and 6+6 candidate ACC/FUO slices,
  not 24 independent atoms
