# Design

## Boundaries

The adapters are construction scaffolding, not a new product ABI.  They:

1. read only; every bridge/consumer call hashes the pack before and after and
   fails with `SOURCE_MUTATION`;
2. never relax a reader schema gate -- `nf_reader` still refuses `@2`, and the
   04 projection is a separate scratch manifest;
3. never rewrite an oracle; `executable=false` and `PLANNED_NOT_EXECUTED`
   stay as recorded.

## Schema bridge

| Pack | Schema | Reader used |
|---|---|---|
| Z1/Z2 | `FHS5.PLP.<W>.SourceManifest@2` | `g3pack`, `tpm_contracts_nf` |
| B0-MP 04 | `FHS5.PLP.PH01.W1.B0MP.SourceManifest@1` | B0 strict reader |
| projection | `FHS5.PLP.B0MP.SourceManifest.NF@1` | `nf_reader.inspect_generic` |

## Guide verified pair

`guide_nf.reconcile_guide_delta` accepts `original_verifier=None`.  The B0
wrapper rejects `None`, re-hashes each period's evidence, requires distinct
period ids/nonces, and only then calls the original function with a real
verifier callable.  Same OS principal is recorded as `AUTHOR_SELF_CHECK`.

## Evidence

The harness writes a run root under `R\B0_WORK\r2-<run_id>`; the delivery
freezes those bytes into `PAYLOAD_MANIFEST.json` (self-excluded), and a fresh
process performs the B1 readback before `CLOSEOUT.md`/`HANDOFF.md` and the
external seal are produced.
