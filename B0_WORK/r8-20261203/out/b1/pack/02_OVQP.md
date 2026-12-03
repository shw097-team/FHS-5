# 02｜B1 OVQP

## A frozen
- first operation `W1-O1/W1-HOST-01` kind `POS`.
- expected: real CODEX-local consumed raw with consumer_id/consumed_sha256/readback_at; no raw => `HOST_PENDING`.
- negative: skill bytes as Loaded => `HOST_PENDING`; cross-host => `HOST_ABI_DRIFT`.

## B realization
- `r8b0.host01` selects the original seven-key WorkOrder from Z1, verifies the case fixture/oracle pins, renders the full clause context, and invokes a fresh `r8b0.consumer` process.

## C actual
- filled by `b1/host01/receipt.json` and `b1/host01/admission.json`.
