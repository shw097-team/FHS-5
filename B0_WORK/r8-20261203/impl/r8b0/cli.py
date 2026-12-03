"""Thin product entry used by Host/C6 evidence."""
from __future__ import annotations

import argparse
import json
import os
import socket
import time
from pathlib import Path

from . import bridge_orig
from .errors import PlpError
from .orig import Z1, Z1_SHA, zpack


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="r8b0.cli")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("inspect")
    a.add_argument("--pack", default=str(Z1))
    a.add_argument("--expect-manifest", default=Z1_SHA)
    a.add_argument("--out", required=True)
    b = sub.add_parser("explain")
    b.add_argument("--pack", default=str(Z1))
    b.add_argument("--expect-manifest", default=Z1_SHA)
    b.add_argument("--case", required=True)
    b.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    try:
        pack, _ = zpack(Path(args.pack), args.expect_manifest)
        if args.cmd == "inspect":
            result = bridge_orig.inspect_package(pack)
        else:
            result = bridge_orig.explain_case(pack, args.case)
        out = Path(args.out).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps({
            "ok": True,
            "cmd": args.cmd,
            "pid": os.getpid(),
            "host": socket.gethostname(),
            "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "out": str(out),
        }, ensure_ascii=False))
        return 0
    except PlpError as exc:
        print(json.dumps(exc.as_dict(), ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
