# 01｜B1 RECP

## First admitted operation
- seven keys: `FHS-5_PLP` / `FHS-5_PLP/W1` / `W1-NF-01` / `GENERIC_CODEX_NATIVE_FIRST` / `W1` / `W1-O1` / `W1-HOST-01`
- entry: `python -B -m r8b0.host01 --z1 <Z1> --expect-manifest <pin> --out <dir>`
- expected: a fresh consumer receipt with `consumer_id`, `consumed_sha256`, `readback_at`, `scope_echo=W1-NF-01`
- effect: none; `effect_applied=false`; WriteSet is the new out directory only
- rollback: delete the new out directory; sources are read-only

## Remaining B1
- every ID in `RVI.json.B1_min` not admitted here is `NOT_ADMITTED` with typed next.
- W2 protected effect, S5, W3/W4, Release are out of scope.
