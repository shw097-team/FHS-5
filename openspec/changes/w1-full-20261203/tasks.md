# Tasks

## 1. Full inventory

- [x] 1.1 Load the real 67 ECP closure matrix
- [x] 1.2 Build R=80 from 67 ECP + 13 cases
- [x] 1.3 Record V_B0=2, V_existing=0, I=0, B1_min=78
- [x] 1.4 Build the 67-row construction matrix

## 2. Main-path correction

- [x] 2.1 Remove main-path accepted=True
- [x] 2.2 Mark B0 NOT_ACCEPTED_FINAL pending full B1
- [x] 2.3 Keep checker/consumer as local verification, not external independent

## 3. W1-MP

- [x] 3.1 Write 00_ORSP
- [x] 3.2 Write 01_RECP
- [x] 3.3 Write 02_OVQP / 13-case status
- [x] 3.4 Write 03_START
- [x] 3.5 Write 04_SOURCE_MANIFEST
- [x] 3.6 Write 05_EVIDENCE_LEDGER

## 4. Remaining work

- [ ] 4.1 Build 11 BUILD_FIRST ECP rows
- [ ] 4.2 Obtain 4 external Host/SoD receipts
- [ ] 4.3 Obtain 5 protected-effect grants / W2 decisions
- [ ] 4.4 Close remaining ABI/R3 cases
- [ ] 4.5 Recompute B1_min and final B0 acceptance
- [ ] 4.6 Final W1-MP formal closeout

## 5. Delivery

- [x] 5.1 W2 minimal fresh consumer
- [ ] 5.2 Commit and push
- [ ] 5.3 Remote exact-byte readback
