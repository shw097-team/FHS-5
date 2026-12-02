#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""API-01 necessary NEG suite on the frozen Z1 pack."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload", required=True)
    ap.add_argument("--z1", required=True)
    ap.add_argument("--worktree", required=True)
    ap.add_argument("--expect-z1-sha", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    payload = Path(args.payload)
    z1 = Path(args.z1)
    wt = Path(args.worktree)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    scratch = out / "scratch"
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)

    sys.path[:0] = [str(payload / "code" / "impl"), str(payload / "code" / "check"),
                    str(wt / "W1" / "impl"), str(wt / "G3_20261127" / "lib")]
    import b0_common as c  # noqa: E402
    import b0_g3_bridge as bridge  # noqa: E402
    import body_resolver as br  # noqa: E402

    z1_sha = c.sha256_file(z1 / "05_W1_SOURCE_MANIFEST.json")
    if z1_sha != args.expect_z1_sha:
        raise SystemExit(json.dumps({"verdict": "FAIL", "token": "PIN_MISMATCH",
                                     "observed": z1_sha}, ensure_ascii=False))
    results = []

    def add(name, token, ok, detail="", skipped=False):
        results.append({"name": name, "token": token, "ok": bool(ok),
                        "skipped": bool(skipped), "detail": detail})

    def expect(name, fn, token):
        try:
            fn()
            add(name, "NONE", False, "accepted")
        except c.B0Error as exc:
            add(name, exc.token, exc.token == token, exc.detail)
        except Exception as exc:  # noqa: BLE001
            add(name, type(exc).__name__, False, str(exc))

    for name, rel in (("path_dotdot", "../outside"),
                      ("path_ads", "a:b"),
                      ("path_unc", "//server/share"),
                      ("path_absolute", "/etc/passwd"),
                      ("path_backslash", "a\\b"),
                      ("path_dot_segment", "a/../b")):
        expect(name, lambda r=rel: bridge.probe_path(str(z1), r), "PATH_OUTSIDE_ROOT")

    # Junction escape.
    junction = scratch / "junction"
    subprocess.run(["cmd", "/c", "mklink", "/J", str(junction), str(z1)],
                   capture_output=True)
    if junction.exists():
        expect("junction", lambda: c.resolve_inside(scratch, "junction/05_W1_SOURCE_MANIFEST.json"),
               "PATH_OUTSIDE_ROOT")
    else:
        add("junction", "SKIP_NOT_AVAILABLE", True,
            "reparse creation unavailable in this sandbox; path traversal is covered by other NEG",
            skipped=True)

    # Oversize.
    big = scratch / "big.md"
    big.write_bytes(b"a" * (9 * 1024 * 1024))
    expect("oversize", lambda: c.read_bounded(big, "big.md"), "OVERSIZE_FILE")

    # Strict JSON.
    dup = scratch / "dup.json"
    dup.write_text('{"a":1,"a":2}', encoding="utf-8")
    nan = scratch / "nan.json"
    nan.write_text('{"a":NaN}', encoding="utf-8")
    bad = scratch / "bad.json"
    bad.write_bytes(b"\xff\xfe\x00")
    expect("dup_json", lambda: c.strict_json(dup.read_bytes(), "dup"), "STRICT_JSON_REJECT")
    expect("nan_json", lambda: c.strict_json(nan.read_bytes(), "nan"), "STRICT_JSON_REJECT")
    expect("invalid_utf8", lambda: c.strict_json(bad.read_bytes(), "bad"), "UTF8_INVALID")

    # Heading-only and wrong heading.
    text = (z1 / "00_W1_PI_PD.md").read_text(encoding="utf-8-sig")
    clauses = br.parse_clauses(text, "00_W1_PI_PD.md",
                               c.sha256_file(z1 / "00_W1_PI_PD.md"))
    heading_only = [cl for cl in clauses if cl["is_heading_only"]]
    if heading_only:
        h = heading_only[0]["heading"]
        expect("heading_only", lambda: bridge.resolve_clause(str(z1), "00_W1_PI_PD.md", h, z1_sha),
               "BODY_RESOLVER_UNBOUND")
    else:
        add("heading_only", "NO_FIXTURE", False)
    expect("wrong_heading",
           lambda: bridge.resolve_clause(str(z1), "00_W1_PI_PD.md", "no-such-heading", z1_sha),
           "BODY_RESOLVER_UNBOUND")

    # Wrong scope.
    exp = bridge.explain_slice(str(z1), "all", None, z1_sha)
    expect("wrong_scope", lambda: bridge.render_agent_context(exp, "Codex", "W2-NF-01"),
           "CONTEXT_SCOPE_MISMATCH")

    # Child-bearing clause and typed exception.
    child = next((s for s in exp["sections"] if s.get("children")), None)
    add("child_bearing", "CHILDREN", child is not None,
        str(len(child["children"])) if child else "none")
    target = next((s for s in exp["sections"]
                   if s["path"] == "00_W1_PI_PD.md"
                   and s["line_start"] == 321 and s["line_end"] == 335), None)
    add("parent_present", "PARENT", bool(target and target.get("parent")),
        str(target.get("parent"))[:120] if target else "none")
    exc = next((s for s in exp["sections"] if s.get("exceptions")), None)
    add("typed_exception", "EXCEPTION", exc is not None,
        json.dumps(exc["exceptions"], ensure_ascii=False)[:200] if exc else "none")

    # Schema mutation on a scratch pack.
    pack = scratch / "FHS-5_PLP_W1_NATIVE_FIRST"
    shutil.copytree(z1, pack)
    m = json.loads((pack / "05_W1_SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
    m["schema"] = "BAD.SCHEMA"
    (pack / "05_W1_SOURCE_MANIFEST.json").write_text(
        json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    expect("schema_mutation", lambda: bridge.inspect_package(str(pack), None),
           "SOURCE_INTEGRITY_FAILED")
    for r in results:
        if r["name"] == "schema_mutation" and "DIR_IDENTITY" in r.get("detail", ""):
            r["ok"] = False
            r["detail"] = "schema predicate masked by DIR_IDENTITY"

    shutil.rmtree(scratch, ignore_errors=True)
    skipped = [r for r in results if r.get("skipped")]
    ok = all(r["ok"] for r in results if not r.get("skipped"))
    receipt = {
        "schema": "FHS5.PLP.B0.Api01NegSuite@1",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "z1_manifest_sha256": z1_sha,
        "results": results,
        "passed": sum(1 for r in results if r["ok"] and not r.get("skipped")),
        "skipped": [r["name"] for r in skipped],
        "failed": [r["name"] for r in results if not r["ok"]],
        "verdict": ("PASS_WITH_SKIPS" if skipped else "PASS") if ok else "FAIL",
    }
    (out / "API01_NEG_SUITE.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": receipt["verdict"], "failed": receipt["failed"],
                      "count": len(results)}, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
