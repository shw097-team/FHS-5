"""Read a frozen Case Owner realization without changing original fixtures."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="plp-realize")
    ap.add_argument("--case", required=True)
    ap.add_argument(
        "--file",
        default=str(Path(__file__).resolve().parent.parent / "out" / "wp_a" / "REALIZATIONS.json"),
    )
    args = ap.parse_args(argv)
    doc = json.loads(Path(args.file).read_text(encoding="utf-8"))
    rows = [r for r in doc.get("cases", []) if r.get("case_id") == args.case]
    if not rows:
        print(json.dumps({"ok": False, "token": "REALIZATION_NOT_FOUND", "case": args.case}))
        return 2
    print(json.dumps({"ok": True, "realization": rows[0]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
