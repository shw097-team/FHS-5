"""Build the minimal W1_B0 delivery from the clean out-final run."""
from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\b0-r2-20261201").resolve()
OUT = W / r"B0_WORK\w1-generic-20261203\out-final"
PRODUCT = W / r"B0_WORK\w1-generic-20261203\plp_generic"
DEL = (W / r"deliveries\FHS-5_PLP_PH01_W1_B0-GENERIC_20261203").resolve()


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def copy_file(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def digest_tree(root: Path, exclude: set[str] | None = None) -> list[dict]:
    exclude = exclude or set()
    rows = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = str(p.relative_to(root)).replace("\\", "/")
        if rel in exclude:
            continue
        rows.append({"path": rel, "bytes": p.stat().st_size, "sha256": sha(p)})
    return rows


def main() -> int:
    if not str(DEL).startswith(str(W)):
        raise SystemExit(f"unsafe delivery path: {DEL}")
    if DEL.exists():
        shutil.rmtree(DEL)
    DEL.mkdir(parents=True)

    for name in ("CLOSEOUT.md", "HANDOFF.md", "summary.json"):
        copy_file(OUT / name, DEL / name)
    for name in ("candidate.json", "acceptance.json", "CH.md", "SEAL.json", "LASTGOOD.json"):
        copy_file(OUT / "b0" / name, DEL / "B0" / name)
    for name in ("RVI.json", "CONTRACT.md", "admission.json", "receipt.json",
                 "consumer.json", "acceptance.json"):
        copy_file(OUT / "b1" / name, DEL / "B1" / name)
    for name in ("AUTHORITY.json", "SOURCE_APPLICABILITY.json", "REALIZATIONS.json"):
        copy_file(OUT / "wp_a" / name, DEL / "WP_A" / name)
    shutil.copytree(PRODUCT, DEL / "PRODUCT" / "plp_generic",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copytree(OUT, DEL / "EVIDENCE" / "run-final",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

    readme = """# W1_B0 → B1 Generic-only delivery

- B0 candidate: `B0-GENERIC-20261203-01` / `SCOPED_B0_QUALIFIED`
- B1 contract: `B1/CONTRACT.md`; first admission `W1-R3-02` (`HOST_PENDING`)
- Product: `PRODUCT/plp_generic` (stdlib + markdown-it-py; no PH02 imports)
- Evidence: `EVIDENCE/run-final` (Q1-Q8, WP-A, B0, B1)

## Read order

1. `CLOSEOUT.md`
2. `B0/candidate.json`, `B0/acceptance.json`, `B0/SEAL.json`
3. `B1/RVI.json`, `B1/CONTRACT.md`, `B1/admission.json`
4. `EVIDENCE/run-final/summary.json`

## Boundaries

No W1 full wave, PH01 completion, W2 protected effect, S5, W3/W4, Release,
or external independent acceptance is claimed.
"""
    (DEL / "README.md").write_text(readme, encoding="utf-8")
    members = digest_tree(DEL, exclude={"DELIVERY_MANIFEST.json"})
    manifest = {
        "schema": "FHS5.PLP.DeliveryManifest@1",
        "delivery": "FHS-5_PLP_PH01_W1_B0-GENERIC_20261203",
        "candidate": "B0-GENERIC-20261203-01",
        "generated_at": "2026-12-03",
        "member_count": len(members),
        "members": members,
        "aggregate_sha256": hashlib.sha256(
            json.dumps(members, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":")).encode("utf-8")
        ).hexdigest(),
        "claim_ceiling": "SCOPED_B0_QUALIFIED + one B1 admission; no release/protected effect",
    }
    (DEL / "DELIVERY_MANIFEST.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps({"delivery": str(DEL), "members": len(members),
                      "aggregate": manifest["aggregate_sha256"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
