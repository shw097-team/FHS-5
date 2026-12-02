"""Fresh-process consumer of a rendered PLP agent context."""
from __future__ import annotations

import argparse
import json
import os
import platform
import socket
import sys
import time
from pathlib import Path

from .strict import sha256_bytes


def _block(text: str, clause_id: str) -> str:
    marker = f"] {clause_id} @ "
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.startswith("## [") and marker in line:
            start = i
            break
    if start is None:
        raise SystemExit(f"CLAUSE_NOT_FOUND:{clause_id}")
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## ["):
            end = j
            break
    return "\n".join(lines[start:end])


def consume(
    context_path: Path,
    *,
    expect_sha: str,
    clause_id: str,
    require: list[str],
    out_path: Path,
    consumer_id: str,
    expect_source_set: str | None = None,
) -> dict:
    def emit(receipt: dict) -> dict:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return receipt

    raw = context_path.read_bytes()
    got = sha256_bytes(raw)
    if got.lower() != expect_sha.lower():
        return emit({
            "ok": False,
            "schema": "FHS5.PLP.Consumer.Receipt@1",
            "token": "BYTES_MISMATCH",
            "expected": expect_sha,
            "actual": got,
            "consumed": False,
        })
    text = raw.decode("utf-8")
    if expect_source_set:
        source_line = next(
            (ln for ln in text.splitlines() if ln.startswith("source_set_sha256:")), ""
        )
        if expect_source_set not in source_line:
            return emit({
                "ok": False,
                "schema": "FHS5.PLP.Consumer.Receipt@1",
                "token": "PACK_PIN_MISMATCH",
                "expected_source_set": expect_source_set,
                "source_line": source_line,
                "consumed": False,
            })
    block = _block(text, clause_id)
    missing = [token for token in require if token not in block]
    used_fields = ["context_sha256", "clause_id", "clause_text"]
    decision = "GO" if not missing else "NO_GO"
    receipt = {
        "ok": not missing,
        "schema": "FHS5.PLP.Consumer.Receipt@1",
        "consumer_id": consumer_id,
        "pid": os.getpid(),
        "host": socket.gethostname(),
        "platform": platform.platform(),
        "python": sys.version.split()[0],
        "context_path": str(context_path),
        "context_sha256": got,
        "clause_id": clause_id,
        "clause_sha256": sha256_bytes(block.encode("utf-8")),
        "clause_bytes": len(block.encode("utf-8")),
        "used_fields": used_fields,
        "required_tokens": require,
        "missing_tokens": missing,
        "decision": decision,
        "consumed": not missing,
        "readback": True,
        "readback_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    out_path = out_path.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")
    return receipt


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="plp-consumer")
    ap.add_argument("--context", required=True)
    ap.add_argument("--expect-sha", required=True)
    ap.add_argument("--clause", required=True)
    ap.add_argument("--require", action="append", default=[])
    ap.add_argument("--out", required=True)
    ap.add_argument("--consumer-id", required=True)
    ap.add_argument("--expect-source-set")
    args = ap.parse_args(argv)
    try:
        receipt = consume(
            Path(args.context),
            expect_sha=args.expect_sha,
            clause_id=args.clause,
            require=args.require,
            out_path=Path(args.out),
            consumer_id=args.consumer_id,
            expect_source_set=args.expect_source_set,
        )
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"ok": False, "token": "CONSUMER_UNVERIFIED", "detail": str(exc)}))
        return 2
    print(json.dumps(receipt, ensure_ascii=False))
    return 0 if receipt.get("ok") else 2


if __name__ == "__main__":
    raise SystemExit(main())
