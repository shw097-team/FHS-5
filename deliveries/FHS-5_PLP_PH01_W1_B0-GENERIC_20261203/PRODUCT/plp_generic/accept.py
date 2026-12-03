"""Independent acceptance process: only accepts when checker and consumer pass."""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="plp-accept")
    ap.add_argument("--checker", required=True)
    ap.add_argument("--consumer", required=True)
    ap.add_argument("--template", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    checker = json.loads(Path(args.checker).read_text(encoding="utf-8"))
    consumer = json.loads(Path(args.consumer).read_text(encoding="utf-8"))
    template = json.loads(Path(args.template).read_text(encoding="utf-8"))
    ok = bool(checker.get("ok")) and bool(consumer.get("ok"))
    doc = dict(template)
    doc.update(
        {
            "schema": "FHS5.PLP.B0.Acceptance@1",
            "accepted": ok,
            "status": "SCOPED_B0_QUALIFIED" if ok else "NOT_ACCEPTED",
            "acceptance_type": "CONDITIONAL_OWNER_DELEGATION",
            "checker_ref": "B0/checker.json",
            "checker_ok": bool(checker.get("ok")),
            "checker_checks": checker.get("check_count"),
            "consumer_ref": "B1/consumer.json",
            "consumer_ok": bool(consumer.get("ok")),
            "accepted_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "not_claimed": template.get(
                "not_claimed",
                [
                    "W1 full wave",
                    "PH01 completion",
                    "protected effect",
                    "S5",
                    "W3/W4",
                    "Release",
                    "external independent",
                ],
            ),
        }
    )
    p = Path(args.out).resolve()
    p.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    print(json.dumps({"accepted": ok, "checker": checker.get("ok"),
                      "consumer": consumer.get("ok")}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
