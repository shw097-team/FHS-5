"""C1 W0 source consumption: handoff + P8 receipt + 44-item checklist."""
from __future__ import annotations

import argparse
import json
import os
import platform
import socket
import sys
import time
from pathlib import Path

from .errors import PlpError, fail
from .orig import (
    W0,
    W0_CHECKLIST_SHA,
    W0_HANDOFF_SHA,
    W0_RECEIPT_SHA,
    sha256_bytes,
    sha256_file,
)
from .strict import canonical_sha, strict_json_file

HANDOFF = W0 / "13" / "09_DELIVERY" / "W0_HANDOFF.md"
RECEIPT = W0 / "13" / "07_CONSUMER" / "runs" / "20261128T000245-5dc3792c" / "receipt.json"
CHECKLIST = W0 / "w1_out_pos" / "w1_checklist.json"


def _inside(root: Path, path: Path) -> bool:
    try:
        Path(path).resolve().relative_to(Path(root).resolve())
        return True
    except ValueError:
        return False


def consume(
    *,
    receipt: Path = RECEIPT,
    checklist: Path = CHECKLIST,
    handoff: Path = HANDOFF,
    expected_receipt_sha: str = W0_RECEIPT_SHA,
    expected_scope: str = "W0",
    locator_root: Path = W0,
) -> dict:
    for label, p, want in (
        ("receipt", receipt, W0_RECEIPT_SHA),
        ("checklist", checklist, W0_CHECKLIST_SHA),
    ):
        if not Path(p).is_file():
            fail("HANDOFF_INCOMPLETE", f"{label} absent")
        got = sha256_file(Path(p))
        if label == "receipt":
            if got.lower() != expected_receipt_sha.lower():
                fail("RECEIPT_SHA_MISMATCH", got)
        elif got.lower() != want.lower():
            fail("PIN_MISMATCH_ORACLE", label)
    if not Path(handoff).is_file():
        fail("HANDOFF_INCOMPLETE", "handoff absent")
    if not _inside(locator_root, checklist) or not _inside(locator_root, receipt):
        fail("RECEIPT_LOCATOR_OUTSIDE", str(locator_root))

    handoff_text = Path(handoff).read_text(encoding="utf-8")
    required = ("handoff_id", "case_set", "evidence_manifest_sha256", "44")
    missing = [t for t in required if t.lower() not in handoff_text.lower()]
    if missing:
        fail("HANDOFF_INCOMPLETE", ",".join(missing))
    if sha256_file(Path(handoff)).lower() != W0_HANDOFF_SHA.lower():
        fail("PIN_MISMATCH_ORACLE", "handoff")
    if expected_scope:
        import re
        m = re.search(r"from_stage\**?\s*[：:]\s*`?([^`\n]+)`?", handoff_text)
        from_stage = m.group(1) if m else ""
        if expected_scope not in from_stage:
            fail("SCOPE_MISMATCH", f"{expected_scope} not in from_stage {from_stage!r}")

    cl = strict_json_file(Path(checklist))
    items = cl.get("items")
    if not isinstance(items, list) or len(items) != 44:
        fail("HANDOFF_INCOMPLETE", f"items={len(items) if isinstance(items,list) else '?'}")
    readback = []
    for item in items:
        ident = f"{item.get('case_id')}/{item.get('run_id')}"
        readback.append(
            {
                "item": ident,
                "kind": item.get("kind"),
                "verdict": item.get("w0_verdict"),
                "receipt": item.get("receipt"),
                "sha256": canonical_sha(item),
            }
        )
    if len({r["item"] for r in readback}) != 44:
        fail("HANDOFF_INCOMPLETE", "duplicate item ids")

    rc = strict_json_file(Path(receipt))
    checks = rc.get("checks")
    nchecks = len(checks) if isinstance(checks, list) else int(checks or 0)
    if nchecks != 863 or rc.get("consumed") is not True or rc.get("validation_ok") is not True:
        fail("PIN_MISMATCH_ORACLE", f"checks={nchecks}")
    for field in ("consumer_id", "pack", "repo", "handoff_sha256", "evidence_manifest_sha256"):
        if field not in rc:
            fail("HANDOFF_INCOMPLETE", field)

    return {
        "ok": True,
        "schema": "FHS5.PLP.B0.W0Consume@1",
        "consumer_id": f"w0-consumer-{socket.gethostname()}-{os.getpid()}",
        "pid": os.getpid(),
        "host": socket.gethostname(),
        "platform": platform.platform(),
        "python": sys.version.split()[0],
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "scope_echo": expected_scope,
        "handoff": {
            "path": str(handoff),
            "bytes": Path(handoff).stat().st_size,
            "sha256": sha256_file(Path(handoff)),
            "handoff_id": "W0-NF-HANDOFF-20261125-03",
        },
        "receipt": {
            "path": str(receipt),
            "sha256": sha256_file(Path(receipt)),
            "checks": nchecks,
            "consumed": rc.get("consumed"),
            "validation_ok": rc.get("validation_ok"),
            "consumer_id": rc.get("consumer_id"),
        },
        "checklist": {
            "path": str(checklist),
            "sha256": sha256_file(Path(checklist)),
            "items": len(readback),
            "readback": readback,
            "readback_sha256": canonical_sha(readback),
        },
        "used_fields": [
            "handoff.handoff_id",
            "handoff.case_set",
            "receipt.checks",
            "receipt.consumed",
            "checklist.items[44]",
        ],
        "readback": True,
        "effect_applied": False,
        "write_set": [],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="r8b0.w0")
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode", default="pos")
    args = ap.parse_args(argv)
    out = Path(args.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    scratch = out.parent / "scratch"
    scratch.mkdir(parents=True, exist_ok=True)
    try:
        if args.mode == "pos":
            receipt = consume()
            token = None
        elif args.mode == "pin":
            receipt = consume(expected_receipt_sha="0" * 64)
            token = None
        elif args.mode == "tamper":
            bad = scratch / "tampered_receipt.json"
            data = bytearray(RECEIPT.read_bytes())
            data[len(data) // 2] ^= 0x01
            bad.write_bytes(bytes(data))
            receipt = consume(receipt=bad)
            token = None
        elif args.mode == "outside":
            receipt = consume(locator_root=out.parent.parent)
            token = None
        elif args.mode == "scope":
            receipt = consume(expected_scope="W1")
            token = None
        elif args.mode == "partial":
            bad = scratch / "partial_handoff.md"
            bad.write_text("# partial\nscope: W0\n", encoding="utf-8")
            receipt = consume(handoff=bad)
            token = None
        else:
            raise SystemExit(f"unknown mode {args.mode}")
    except PlpError as exc:
        payload = {
            "ok": False,
            "mode": args.mode,
            "token": exc.token,
            "detail": exc.detail,
            "consumed": False,
            "effect_applied": False,
        }
        out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(payload, ensure_ascii=False))
        return 0 if args.mode != "pos" else 2
    out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": receipt["ok"], "mode": args.mode}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
