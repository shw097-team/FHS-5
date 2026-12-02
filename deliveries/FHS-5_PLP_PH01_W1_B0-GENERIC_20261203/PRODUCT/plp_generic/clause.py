"""Deterministic markdown clause index with parent/child/NEG/Exception spans."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Iterable

from .errors import fail
from .pack import Pack
from .strict import sha256_bytes

ID_RE = re.compile(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+){1,6}\b")
CASE_ID_RE = re.compile(r"^[A-Z][A-Z0-9]*-(?:[A-Z0-9]+-)*[0-9]{2}$")
NUM_HEADING_RE = re.compile(r"^(\d+(?:\.\d+)+)\b")
ATX_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
SETEXT_RE = re.compile(r"^(=+|-+)\s*$")
FENCE_RE = re.compile(r"^\s*(```+|~~~+)")


@dataclass(frozen=True)
class Clause:
    local_id: str
    kind: str
    role: str
    path: str
    line_start: int
    line_end: int
    title: str
    text: str
    sha256: str
    heading_path: tuple[str, ...]
    parent_id: str | None = None
    child_ids: tuple[str, ...] = ()
    neg: tuple[str, ...] = ()
    exceptions: tuple[str, ...] = ()
    level: int = 0

    def as_ref(self) -> dict:
        return {
            "local_id": self.local_id,
            "kind": self.kind,
            "role": self.role,
            "path": self.path,
            "line_start": self.line_start,
            "line_end": self.line_end,
            "title": self.title,
            "sha256": self.sha256,
            "heading_path": list(self.heading_path),
            "parent_id": self.parent_id,
            "child_ids": list(self.child_ids),
            "neg": list(self.neg),
            "exceptions": list(self.exceptions),
        }


@dataclass
class ClauseIndex:
    clauses: list[Clause] = field(default_factory=list)
    by_id: dict[str, list[Clause]] = field(default_factory=dict)
    by_title: dict[str, list[Clause]] = field(default_factory=dict)

    def add(self, clause: Clause) -> None:
        self.clauses.append(clause)
        self.by_id.setdefault(clause.local_id, []).append(clause)
        if clause.kind == "section":
            key = re.sub(r"\s+", " ", clause.title.strip().lower())
            self.by_title.setdefault(key, []).append(clause)

    def add_alias(self, alias: str, clause: Clause) -> None:
        rows = self.by_id.setdefault(alias, [])
        if not any(
            r.path == clause.path and r.line_start == clause.line_start and r.kind == clause.kind
            for r in rows
        ):
            rows.append(clause)

    def find_title(self, needle: str) -> list[Clause]:
        needle = re.sub(r"\s+", " ", needle.strip().lower())
        rows = [
            c
            for c in self.clauses
            if c.kind == "section" and needle in re.sub(r"\s+", " ", c.title.lower())
        ]
        if not rows:
            fail("BODY_RESOLVER_UNBOUND", needle)
        return rows

    def find(self, local_id: str) -> list[Clause]:
        rows = self.by_id.get(local_id, [])
        if not rows:
            fail("BODY_RESOLVER_UNBOUND", local_id)
        return sorted(rows, key=lambda c: (c.path, c.line_start, c.kind))

    def section(self, local_id: str) -> Clause | None:
        for row in self.by_id.get(local_id, []):
            if row.kind in ("section", "heading"):
                return row
        return None

    def roles(self) -> set[str]:
        return {c.role for c in self.clauses}


def _slug(text: str, ordinal: int) -> str:
    raw = re.sub(r"[^A-Za-z0-9\u4e00-\u9fff]+", "-", text).strip("-").lower()
    return raw or f"section-{ordinal}"


def _id_in(text: str) -> str | None:
    match = ID_RE.search(text)
    if match:
        return match.group(0)
    num = NUM_HEADING_RE.match(text.strip())
    return num.group(1) if num else None


def _line_texts(text: str) -> list[str]:
    # splitlines() removes one trailing newline at EOF; joining with LF gives a
    # stable span representation while raw bytes remain independently pinned.
    return text.splitlines()


def _span_text(lines: list[str], start: int, end: int) -> str:
    return "\n".join(lines[start - 1 : end])


def _neg_lines(lines: Iterable[str]) -> tuple[str, ...]:
    needles = ("neg", "negative", "拒絕", "拒", "fail", "firstfail", "first_fail")
    return tuple(
        line.strip()
        for line in lines
        if any(n in line.lower() for n in needles) and line.strip()
    )


def _exception_lines(lines: Iterable[str]) -> tuple[str, ...]:
    needles = ("exception", "例外", "except")
    return tuple(
        line.strip()
        for line in lines
        if any(n in line.lower() for n in needles) and line.strip()
    )


def _is_table_row(line: str) -> bool:
    s = line.strip()
    return s.startswith("|") and s.endswith("|") and s.count("|") >= 2


def _table_cells(line: str) -> list[str]:
    body = line.strip().strip("|")
    return [c.strip() for c in body.split("|")]


def _parse_file(role: str, relpath: str, text: str, index: ClauseIndex) -> None:
    lines = _line_texts(text)
    headings: list[dict] = []
    in_fence = False
    fence_marker = ""
    i = 0
    ordinal = 0
    while i < len(lines):
        line = lines[i]
        fence = FENCE_RE.match(line)
        if fence:
            marker = fence.group(1)[:3]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
                fence_marker = ""
            i += 1
            continue
        if in_fence:
            i += 1
            continue
        m = ATX_RE.match(line)
        if m:
            ordinal += 1
            headings.append(
                {
                    "level": len(m.group(1)),
                    "title": m.group(2).strip(),
                    "start": i + 1,
                }
            )
            i += 1
            continue
        if i + 1 < len(lines) and line.strip() and SETEXT_RE.match(lines[i + 1]):
            ordinal += 1
            level = 1 if lines[i + 1].strip().startswith("=") else 2
            headings.append({"level": level, "title": line.strip(), "start": i + 1})
            i += 2
            continue
        i += 1

    # Build section spans.  A section ends immediately before the next heading
    # of any level; children are determined from the heading stack.
    for pos, heading in enumerate(headings):
        end = (headings[pos + 1]["start"] - 1) if pos + 1 < len(headings) else len(lines)
        start = heading["start"]
        if end < start:
            end = start
        title = heading["title"]
        local = _id_in(title) or _slug(title, ordinal)
        span_lines = lines[start - 1 : end]
        body = _span_text(lines, start, end)
        # nearest previous heading with a lower level
        parent = None
        for prev in reversed(headings[:pos]):
            if prev["level"] < heading["level"]:
                parent = _id_in(prev["title"]) or _slug(prev["title"], pos)
                break
        children = []
        for nxt in headings[pos + 1 :]:
            if nxt["level"] <= heading["level"]:
                break
            if nxt["level"] == heading["level"] + 1:
                children.append(_id_in(nxt["title"]) or _slug(nxt["title"], pos))
        index.add(
            Clause(
                local_id=local,
                kind="section",
                role=role,
                path=relpath,
                line_start=start,
                line_end=end,
                title=title,
                text=body,
                sha256=sha256_bytes(body.encode("utf-8")),
                heading_path=tuple(
                    h["title"]
                    for h in headings[:pos]
                    if h["level"] < heading["level"]
                ),
                parent_id=parent,
                child_ids=tuple(children),
                neg=_neg_lines(span_lines),
                exceptions=_exception_lines(span_lines),
                level=heading["level"],
            )
        )

    # Add table rows that begin with a stable ID.  These are often the only
    # concrete requirement/case records in the ECP/TQAEP files.
    current_heading = None
    heading_starts = {h["start"]: h for h in headings}
    last_heading_title = ""
    for n, line in enumerate(lines, start=1):
        if n in heading_starts:
            last_heading_title = heading_starts[n]["title"]
        if not _is_table_row(line):
            continue
        cells = _table_cells(line)
        if not cells:
            continue
        first = cells[0]
        ids = [m.group(0) for m in ID_RE.finditer(line)]
        local = ids[0] if ids else None
        if not local:
            continue
        kind = "case" if CASE_ID_RE.match(local) else "table_row"
        row_clause = Clause(
                local_id=local,
                kind=kind,
                role=role,
                path=relpath,
                line_start=n,
                line_end=n,
                title=first,
                text=line,
                sha256=sha256_bytes(line.encode("utf-8")),
                heading_path=(last_heading_title,) if last_heading_title else (),
                parent_id=_id_in(last_heading_title),
                neg=_neg_lines([line]),
                exceptions=_exception_lines([line]),
            )
        index.add(row_clause)
        for alias in ids[1:]:
            index.add_alias(alias, row_clause)


def build_index(pack: Pack) -> ClauseIndex:
    index = ClauseIndex()
    for role in ("PI_PD", "DEV_ECP", "OPS_ECP", "TQAEP", "START"):
        pf = pack.files[role]
        _parse_file(role, pf.relpath, pf.text, index)
    return index


def explain(index: ClauseIndex, local_id: str, *, include_children: bool = True) -> dict:
    if local_id in index.by_id:
        rows = index.find(local_id)
    else:
        rows = index.find_title(local_id)
    primary = next((r for r in rows if r.kind == "section"), rows[0])
    child_ids: list[str] = []
    for row in rows:
        for cid in row.child_ids:
            if cid not in child_ids:
                child_ids.append(cid)
    children = []
    if include_children:
        for cid in child_ids:
            for row in index.by_id.get(cid, []):
                if row.kind == "section":
                    children.append(row.as_ref())
    neg = []
    exc = []
    for row in rows:
        neg.extend(x for x in row.neg if x not in neg)
        exc.extend(x for x in row.exceptions if x not in exc)
    return {
        "local_id": local_id,
        "semantic_state": "BOUND",
        "occurrences": [r.as_ref() for r in rows],
        "full_text": "\n\n".join(r.text for r in rows),
        "parent": primary.parent_id,
        "children": children,
        "neg": neg,
        "exceptions": exc,
        "spans": [
            {
                "path": r.path,
                "line_start": r.line_start,
                "line_end": r.line_end,
                "sha256": r.sha256,
            }
            for r in rows
        ],
    }


def view_slice(index: ClauseIndex, view: str = "all", kinds: list[str] | None = None) -> dict:
    role_filter = {
        "PI": {"PI_PD"},
        "PD": {"PI_PD", "DEV_ECP", "OPS_ECP"},
        "DEV": {"DEV_ECP"},
        "OPS": {"OPS_ECP"},
        "TQAEP": {"TQAEP"},
        "START": {"START"},
        "all": {"PI_PD", "DEV_ECP", "OPS_ECP", "TQAEP", "START"},
    }.get(view)
    if role_filter is None:
        fail("CONTEXT_SCOPE_MISMATCH", f"unknown view {view}")
    kind_filter = set(kinds) if kinds else None
    rows = [
        c
        for c in index.clauses
        if c.role in role_filter and (kind_filter is None or c.kind in kind_filter)
    ]
    rows.sort(key=lambda c: (c.path, c.line_start, c.kind, c.local_id))
    return {
        "view": view,
        "kinds": sorted(kind_filter) if kind_filter else None,
        "clause_refs": [r.as_ref() for r in rows],
        "missing": [],
        "semantic_state": "BOUND",
    }


def find_cases(index: ClauseIndex) -> list[str]:
    ids = []
    for cid, rows in index.by_id.items():
        if any(r.kind == "case" for r in rows) and cid not in ids:
            ids.append(cid)
    return sorted(ids)
