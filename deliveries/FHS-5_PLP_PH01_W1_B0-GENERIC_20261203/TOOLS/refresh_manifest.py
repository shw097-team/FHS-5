import hashlib
import json
from pathlib import Path

DEL = Path(
    r"C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\b0-r2-20261201"
    r"\deliveries\FHS-5_PLP_PH01_W1_B0-GENERIC_20261203"
).resolve()


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


members = []
for p in sorted(DEL.rglob("*")):
    if not p.is_file():
        continue
    rel = str(p.relative_to(DEL)).replace("\\", "/")
    if rel in ("DELIVERY_MANIFEST.json", "REMOTE_HEAD_FINAL.json", "PUBLICATION_READBACK.json"):
        continue
    members.append({"path": rel, "bytes": p.stat().st_size, "sha256": sha(p)})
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
print(json.dumps({"members": len(members), "aggregate": manifest["aggregate_sha256"]}))
