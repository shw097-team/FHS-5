#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Observer positive control for the "zero forbidden effect" claim.

The same digest observer that reports `forbidden_effect_count=0` must first
prove it can see a deliberate change in a scratch tree, and must see the
canonical packs unchanged.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "impl"))

import b0_common as c  # noqa: E402


def run(out_dir: str, packs: list[tuple[str, str]]) -> dict:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    tree = out / "observer_tree"
    tree.mkdir(exist_ok=True)
    for i in range(3):
        (tree / f"f{i}.txt").write_text(f"line {i}\n", encoding="utf-8", newline="\n")
    before = c.digest_dir(tree)
    (tree / "f1.txt").write_text("line 1 CHANGED\n", encoding="utf-8", newline="\n")
    changed = c.digest_dir(tree)
    detected = before["sha256"] != changed["sha256"]
    (tree / "f1.txt").write_text("line 1\n", encoding="utf-8", newline="\n")
    restored = c.digest_dir(tree)
    restored_ok = restored["sha256"] == before["sha256"]

    canonical = []
    for root, pin in packs:
        got = c.digest_dir(root)
        canonical.append({"root": root, "expected": pin, "actual": got["sha256"],
                          "unchanged": got["sha256"] == pin})
    return c.receipt(
        "FHS5.PLP.B0.ObserverControl@1",
        action="observer_positive_control",
        scratch_before=before["sha256"], scratch_changed=changed["sha256"],
        detected_change=detected, restored=restored_ok,
        canonical=canonical,
        observer_capable=bool(detected and restored_ok),
        canonical_all_unchanged=all(x["unchanged"] for x in canonical),
        verdict=("PASS" if detected and restored_ok
                 and all(x["unchanged"] for x in canonical) else "PARTIAL"),
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--pack", action="append", nargs=2,
                    metavar=("ROOT", "PIN"), default=[])
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        res = run(a.out_dir, [(r, p) for r, p in a.pack])
    except Exception as exc:  # noqa: BLE001
        c.emit({"result": "REJECT", "token": getattr(exc, "token", type(exc).__name__),
                "detail": str(exc)}, a.out)
        return 2
    c.emit(res, a.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
