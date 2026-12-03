"""Normalize delivery/evidence text to LF and re-seal hashes over canonical bytes."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\FHS-5_Workspace\worktrees\b0-r2-20261201").resolve()
OUT = W / r"B0_WORK\w1-generic-20261203\out-final"
DEL = W / r"deliveries\FHS-5_PLP_PH01_W1_B0-GENERIC_20261203"
TEXT = {".json", ".md", ".py", ".txt", ".csv", ".yaml", ".yml", ".toml"}


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def lf_file(p: Path) -> None:
    if p.suffix.lower() not in TEXT:
        return
    data = p.read_bytes()
    if b"\x00" in data:
        return
    new = data.replace(b"\r\n", b"\n")
    if new != data:
        p.write_bytes(new)


def normalize(root: Path) -> int:
    n = 0
    for p in root.rglob("*"):
        if p.is_file():
            before = p.stat().st_mtime_ns
            lf_file(p)
            if p.stat().st_mtime_ns != before:
                n += 1
    return n


def candidate_paths() -> list[Path]:
    rows = []
    for p in sorted(OUT.rglob("*")):
        if not p.is_file():
            continue
        rel = str(p.relative_to(OUT)).replace("\\", "/")
        if rel.startswith(("b0/", "b1/")):
            continue
        if rel in ("CLOSEOUT.md", "HANDOFF.md", "summary.json"):
            continue
        rows.append(p)
    return rows


def main() -> int:
    normalize(OUT)
    normalize(DEL)
    rows = [
        {
            "path": str(p.relative_to(OUT)).replace("\\", "/"),
            "bytes": p.stat().st_size,
            "sha256": sha_bytes(p.read_bytes()),
        }
        for p in candidate_paths()
    ]
    candidate = json.loads((DEL / "B0" / "candidate.json").read_text(encoding="utf-8"))
    candidate["files"] = rows
    candidate["file_count"] = len(rows)
    candidate["aggregate_sha256"] = sha_bytes(
        json.dumps(rows, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    )
    for path in (
        OUT / "b0" / "candidate.json",
        DEL / "B0" / "candidate.json",
        DEL / "EVIDENCE" / "run-final" / "b0" / "candidate.json",
    ):
        path.write_text(
            json.dumps(candidate, ensure_ascii=False, indent=2),
            encoding="utf-8",
            newline="\n",
        )
    seal_members = []
    for rel in ("candidate.json", "acceptance.json", "CH.md", "LASTGOOD.json"):
        p = DEL / "B0" / rel
        data = p.read_bytes()
        seal_members.append({"path": f"b0/{rel}", "bytes": len(data),
                             "sha256": sha_bytes(data)})
    seal = json.loads((DEL / "B0" / "SEAL.json").read_text(encoding="utf-8"))
    seal["members"] = seal_members
    seal["member_count"] = len(seal_members)
    seal["aggregate_digest"] = sha_bytes(
        json.dumps(seal_members, ensure_ascii=False, sort_keys=True,
                   separators=(",", ":")).encode("utf-8")
    )
    for path in (DEL / "B0" / "SEAL.json", DEL / "EVIDENCE" / "run-final" / "b0" / "SEAL.json"):
        path.write_text(json.dumps(seal, ensure_ascii=False, indent=2),
                        encoding="utf-8", newline="\n")
    # Keep the checker/acceptance entry points with the delivered product.
    for name in ("checker.py", "accept.py"):
        shutil.copy2(Path(__file__).with_name("plp_generic") / name,
                     DEL / "PRODUCT" / "plp_generic" / name)
    checker = subprocess.run(
        [
            sys.executable,
            "-m",
            "plp_generic.checker",
            "--delivery",
            str(DEL),
            "--out",
            str(DEL / "B0" / "checker.json"),
        ],
        cwd=str(Path(__file__).with_name("plp_generic").parent),
        capture_output=True,
    )
    if checker.returncode != 0:
        print(checker.stdout.decode("utf-8", errors="replace"))
        print(checker.stderr.decode("utf-8", errors="replace"))
        return 2
    accept = subprocess.run(
        [
            sys.executable,
            "-m",
            "plp_generic.accept",
            "--checker",
            str(DEL / "B0" / "checker.json"),
            "--consumer",
            str(DEL / "B1" / "consumer.json"),
            "--template",
            str(DEL / "B0" / "acceptance.json"),
            "--w1-rvi",
            str(DEL / "W1" / "RVI_FULL.json"),
            "--out",
            str(DEL / "B0" / "acceptance.json"),
        ],
        cwd=str(Path(__file__).with_name("plp_generic").parent),
        capture_output=True,
    )
    if accept.returncode != 0:
        print(accept.stdout.decode("utf-8", errors="replace"))
        print(accept.stderr.decode("utf-8", errors="replace"))
        return 2
    # Re-seal after acceptance has the checker/consumer refs.
    seal_members = []
    for rel in ("candidate.json", "acceptance.json", "CH.md", "LASTGOOD.json"):
        p = DEL / "B0" / rel
        data = p.read_bytes()
        seal_members.append({"path": f"b0/{rel}", "bytes": len(data),
                             "sha256": sha_bytes(data)})
    seal["members"] = seal_members
    seal["member_count"] = len(seal_members)
    seal["aggregate_digest"] = sha_bytes(
        json.dumps(seal_members, ensure_ascii=False, sort_keys=True,
                   separators=(",", ":")).encode("utf-8")
    )
    for path in (DEL / "B0" / "SEAL.json", DEL / "EVIDENCE" / "run-final" / "b0" / "SEAL.json"):
        path.write_text(json.dumps(seal, ensure_ascii=False, indent=2),
                        encoding="utf-8", newline="\n")
    subprocess.run([sys.executable, str(Path(__file__).with_name("make_3plus2.py"))], check=True)
    normalize(DEL)
    subprocess.run([sys.executable, str(Path(__file__).with_name("refresh_manifest.py"))], check=True)
    normalize(DEL)
    print(json.dumps({"candidate_files": len(rows),
                      "candidate_aggregate": candidate["aggregate_sha256"],
                      "seal_aggregate": seal["aggregate_digest"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
