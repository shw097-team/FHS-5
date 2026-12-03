# Generic-only W1 B0-MP 3+2 — OVQP

| Q | Predicate | Verdict | Raw |
|---|---|---|---|
| Q1 | C1 / W0 P8 / 44 checklist | PASS | `q1/` |
| Q2 | two packs TPM/Reviewer/trace | PASS | `q2/` |
| Q3 | Bridge four APIs / full body / negatives | PASS | `q3/` |
| Q4 | Guide two modes / nine keys / two periods | PASS | `q4/` |
| Q5 | crosswalk / parity / LastGood | PASS | `q5/` |
| Q6 | Host seven stages / second pack | PASS | `q6/` |
| Q7 | OFF/ON / security / recovery | PASS | `q7/` |
| Q8 | fresh consumer / W2 minimal READ | PASS | `q8/` |

## B0 acceptance

- candidate: `B0-GENERIC-20261203-01`
- files: 152
- aggregate: `7cef5f27561e9fa74893233014422d1b85c25b49b949be9009eb2f813111b32d`
- status: `SCOPED_B0_QUALIFIED_NOT_ACCEPTED_FINAL`
- checker: `B0/checker.json` (independent process)
- acceptance: `B0/acceptance.json` (CONDITIONAL_OWNER_DELEGATION)
- seal: `B0/SEAL.json` (external; independent=false)

## B1 first admission

- B1_min: W1-ABI-01, W1-ABI-02, W1-HOST-02, W1-HOST-03, W1-R3-02, W1-R3-03, W1-R3-04, W1-R3-05, W1-SEC-01
- admitted: `W1-R3-02` / `HOST_PENDING` -> `HOST_PENDING`
- effect_applied: false
- full B1 construction is not claimed.
