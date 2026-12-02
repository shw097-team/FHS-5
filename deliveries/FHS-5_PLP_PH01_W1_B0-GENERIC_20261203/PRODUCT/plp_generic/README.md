# Generic-only PLP product (W1_B0 → B1)

This directory contains the real Generic-only product used for the
2026-12-03 W1_B0 qualification and first B1 admission.

## What it does

- `plp_generic.pack`: strict, bounded, root-confined pack loader. It verifies
  the manifest SHA, every pack member, every asset, and the pack's recorded
  `source_set_sha256`.
- `plp_generic.clause`: deterministic markdown clause index with parent,
  children, NEG, Exception, line spans, and full body text.
- `plp_generic.bridge`: the four Bridge APIs
  (`inspect_package`, `explain_slice`, `render_agent_context`,
  `compare_context`).
- `plp_generic.tpm`: three SPEC / four contract / five view compilation,
  eight-field Reviewer findings, and a source→requirement→case→view trace.
- `plp_generic.guide`: two modes, nine keys, two periods, verifier, and
  `permission_state=NONE_GRANTED`.
- `plp_generic.consumer`: fresh-process context consumer with strict SHA and
  source-set checks.
- `plp_generic.b1`: executable first B1 predicate (`W1-R3-02`).

## Run

```powershell
python -m plp_generic.run_b0 --out .\out
```

The runner writes only under `--out`. It does not modify the source packs,
the real worktree, the W0 history, or any PH02 carrier.

## Claim ceiling

`SCOPED_B0_QUALIFIED` plus one real B1 admission. This is not W1 full wave,
PH01 completion, W2 protected effect, S5, W3/W4, Release, or external
independent acceptance.

## Tests

```powershell
python -m unittest discover -s plp_generic\tests -t .
```
