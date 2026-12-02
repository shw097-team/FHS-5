# B1-MP correction receipt (2026-12-02)

This directory corrects the count arithmetic of
`FHS-5_PLP_PH01_W1_B1-MP@candidate-20261201` without modifying that candidate.

- Candidate aggregate: `df5459780de3394fc2ce87dd5056e13ac94578e0c9d5d6631b24c7077bab1abe`
- Candidate state: `CANDIDATE_NOT_ADOPTED`
- r5 B0 baseline: 130 total / 128 applicable / 2 N/A / V_B0 15 / remaining 113
- Candidate rows: 131 unique, all applicable; NOW 114 / LATER 17
- Candidate declared 146/144 is internally inconsistent
- Corrected self-reading: 146 total / 146 applicable (N/A outside R)
- Corrected union with r5: 148 total / 146 applicable / 2 N/A
- 131 is not corrected 113: it is 113 plus 18 new ACC/FUO/WP atoms

See `B1_RECEIPT_RECONCILIATION.md` and `OWNER_DECISION_REQUEST.md`.
This correction does not adopt B1-MP, does not grant B1 construction, and does
not sign A5/A6.
