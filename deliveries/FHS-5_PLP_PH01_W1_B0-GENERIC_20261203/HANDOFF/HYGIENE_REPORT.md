# Session hygiene report

- `PRIMARY_LAYER.json`: corrected `primary_product` from the non-final delivery
  to `null`; the delivery is now in `candidate_layer`.
- `wrongly_promoted`: records the previous premature primary promotion and its
  correction.
- `discard_layer`: empty; no approved item was discarded.
- `DELIVERY_MANIFEST.json`: refreshed over LF bytes.
- Scratch `B0_WORK/` removed after `REMOTE_HEAD_FINAL.json` was copied to
  `HANDOFF/REMOTE_HEAD_FINAL.json`.
- Session tooling moved to `TOOLS/`; source verification and audit receipts
  moved to `EVIDENCE/`.
- `b0-generic-20261203` archived as implementation-complete; the active W1
  change is `w1-full-20261203` (remaining work explicit).
- `w1-nf-r2-product` remains archived as superseded.
