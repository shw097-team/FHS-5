# W1 full-wave scoped closeout

## Why

The existing B0 product and exact-byte delivery are usable, but the previous
round treated a small 11-item B1 set as W1 closure. The full W1 meaning is
67 ECP (38 DEV + 29 OPS) plus 13 original cases, with ACC/FUO/WP as views.
This change records the full R/V/I inventory and the honest remaining work.

## What Changes

- Add `W1/RVI_FULL.json`: R=80, V_B0=2, V_existing=0, I=0, B1_min=78.
- Add `W1/CONSTRUCTION_MATRIX.json`: per-ECP status with real evidence or a
  named blocker; no fixed 11-item set.
- Add `W1/W1-MP/00..05`: scoped W1-MP closeout, not full-wave completion.
- Withhold final B0 acceptance: `accepted=false`, pending W1 full B1_min=0.
- Add `W2/W2_MINIMAL_CONSUMER.json`: fresh typed read, `NOT_ADMITTED_W1_NOT_FULL`.

## Out of scope

No W2 protected effect, W3/W4, S5, Release, or external independent acceptance.
