# Design

## Source

Z1 = `FHS-5_PLP_W1_NATIVE_FIRST` manifest `f00b4...1566dc`.
Z2 = `FHS-5_PLP_W2_NATIVE_FIRST` manifest `7bdc4...27e0`.
W0 = P8 receipt `1b4bb...a63c`, checklist `96e66...d318`.

## Product

The product is a thin Python package using the standard library plus the
installed markdown-it-py. It does not import any PH02/FHS/SBL/3LM/HGK/Fabric
module. The pack reader is root-confined, strict UTF-8/JSON, bounded, and
TOCTOU-checked. The clause index returns complete bodies with parent, child,
NEG, Exception and line spans.

## Evidence

Each step writes its own JSON under `out/`. The final candidate is an immutable
file list with SHA-256; the seal is external and not self-hashed. The fresh
consumer and B1 consumer run in separate processes.

## Boundaries

No protected effect, W2 ISSUED effect, S5, Release, W3/W4, or external
independent acceptance is claimed.
