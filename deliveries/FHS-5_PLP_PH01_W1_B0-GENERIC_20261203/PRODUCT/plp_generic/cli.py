"""Thin, real entry point for the Generic PLP product."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .bridge import compare_context, explain_slice, inspect_package, render_agent_context
from .clause import build_index, explain
from .consumer import consume
from .errors import PlpError
from .guide import compare_material, receive_package, render_thin, select_advice, verify_periods
from .pack import load_pack
from .tpm import build_contracts, review, write_contract_bundle


def _write(path: Path, obj: dict) -> None:
    path = path.resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def _pack(args) -> tuple:
    pack = load_pack(args.pack, args.expect_manifest)
    return pack, build_index(pack)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="plp")
    sub = ap.add_subparsers(dest="cmd", required=True)

    ins = sub.add_parser("inspect")
    ins.add_argument("--pack", required=True)
    ins.add_argument("--expect-manifest", required=True)
    ins.add_argument("--out", required=True)
    ins.add_argument("--work-id")

    exp = sub.add_parser("explain")
    exp.add_argument("--pack", required=True)
    exp.add_argument("--expect-manifest", required=True)
    exp.add_argument("--id", required=True)
    exp.add_argument("--out", required=True)

    ren = sub.add_parser("render")
    ren.add_argument("--pack", required=True)
    ren.add_argument("--expect-manifest", required=True)
    ren.add_argument("--id", required=True)
    ren.add_argument("--out", required=True)
    ren.add_argument("--target-host", default="Codex")

    tpm = sub.add_parser("tpm")
    tpm.add_argument("--pack", required=True)
    tpm.add_argument("--expect-manifest", required=True)
    tpm.add_argument("--work-id", required=True)
    tpm.add_argument("--out-dir", required=True)

    gd = sub.add_parser("guide")
    gd.add_argument("--pack", required=True)
    gd.add_argument("--expect-manifest", required=True)
    gd.add_argument("--mode", default="PACKAGE_FIRST")
    gd.add_argument("--out", required=True)

    con = sub.add_parser("consume")
    con.add_argument("--context", required=True)
    con.add_argument("--expect-sha", required=True)
    con.add_argument("--clause", required=True)
    con.add_argument("--require", action="append", default=[])
    con.add_argument("--out", required=True)
    con.add_argument("--consumer-id", required=True)
    con.add_argument("--expect-source-set")

    args = ap.parse_args(argv)
    try:
        if args.cmd == "inspect":
            pack, _ = _pack(args)
            res = inspect_package(pack)
            _write(Path(args.out), res)
        elif args.cmd == "explain":
            pack, index = _pack(args)
            res = explain(index, args.id)
            _write(Path(args.out), res)
        elif args.cmd == "render":
            pack, index = _pack(args)
            expl = explain(index, args.id)
            sl = {
                "clause_refs": [
                    {
                        **r,
                        "text": next(
                            (
                                c.text
                                for c in index.by_id.get(args.id, [])
                                if c.path == r["path"] and c.line_start == r["line_start"]
                            ),
                            "",
                        ),
                    }
                    for r in expl["occurrences"]
                ],
                "missing": [],
            }
            res = render_agent_context(
                pack, sl, target_host=args.target_host, scope=pack.scope
            )
            _write(Path(args.out), res)
        elif args.cmd == "tpm":
            pack, index = _pack(args)
            wi = {
                "project_id": pack.manifest.get("project_id"),
                "subject_id": pack.subject,
                "scope": pack.scope,
                "profile": pack.profile,
                "wave": pack.manifest.get("wave_id"),
                "batch_id": pack.manifest.get("batch_id"),
                "work_id": args.work_id,
            }
            contracts = build_contracts(pack, index, wi)
            bundle = write_contract_bundle(contracts, Path(args.out_dir))
            rev = review(pack, index, contracts)
            _write(Path(args.out_dir) / "tpm.json",
                   {"contracts": contracts, "bundle": bundle, "review": rev})
            res = {"bundle": bundle, "review": rev}
        elif args.cmd == "guide":
            pack, _ = _pack(args)
            ctx = receive_package(pack)
            adv = select_advice(ctx, {"subject": pack.subject, "permission_state": "NONE_GRANTED"})
            res = render_thin(args.mode, ctx, adv)
            _write(Path(args.out), res)
        elif args.cmd == "consume":
            res = consume(
                Path(args.context),
                expect_sha=args.expect_sha,
                clause_id=args.clause,
                require=args.require,
                out_path=Path(args.out),
                consumer_id=args.consumer_id,
                expect_source_set=args.expect_source_set,
            )
        else:
            raise SystemExit(2)
    except PlpError as exc:
        print(json.dumps(exc.as_dict(), ensure_ascii=False))
        return 2
    print(json.dumps({"ok": True, "cmd": args.cmd}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
