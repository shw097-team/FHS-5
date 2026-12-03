# w1-full

## ADDED Requirements

### Requirement: Full W1 inventory

The change SHALL construct R from the real 67 ECP and 13 cases, not from a
fixed 11-item B1 set, and SHALL record V_B0 only for actual case receipts.

#### Scenario: fixed-count regression

- **WHEN** a claim uses R=11 or B1_min=9 as W1 full
- **THEN** it is rejected; the recorded values are R=80 and B1_min=78

### Requirement: Honest construction status

Each of the 67 ECP rows SHALL have a status of `B0_LOCAL_MAP`, `BUILD_FIRST`,
`NOT_ADMITTED_EXTERNAL_HOST`, or `NOT_ADMITTED_PROTECTED_EFFECT`, with a real
evidence pointer or a named owner/resume.

#### Scenario: BUILD_FIRST is not PASS

- **WHEN** an ECP row has no real entry/expected/Oracle
- **THEN** it is `BUILD_FIRST` and is not counted as W1 closure

### Requirement: No premature final acceptance

B0 SHALL be `SCOPED_B0_QUALIFIED_NOT_ACCEPTED_FINAL` while
`B1_min_count > 0`.

#### Scenario: B1_min nonempty

- **WHEN** the full RVI has B1_min_count=78
- **THEN** `accepted=false` and `acceptance_type=NOT_FINAL_PENDING_W1_FULL`

### Requirement: W2 minimal typed read

A fresh W2 consumer SHALL read the W1-MP/C-H/B0/B1 status and record
`NOT_ADMITTED_W1_NOT_FULL` with `effect_applied=false`.

#### Scenario: W1 not full

- **WHEN** the W2 consumer reads a scoped W1 closeout
- **THEN** admission is `NOT_ADMITTED_W1_NOT_FULL`, not a W2 grant
