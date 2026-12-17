#!/usr/bin/env python3
"""Recompute quality-review score tables from their per-dimension cells.

Read-only helper: it never writes to the repository.  It recognises tables
with a dimension column (`A1` ... `D3`) and a `权重` column, then recomputes
the weighted total (0-5 dimension scores -> 0-100 total) and compares it with
the report's `总分` row.  This is meant to catch the arithmetic slip in the
2026-11-28 review and to make future reviews reproducible.

Usage:
    python3 meta/tools/quality_score.py <quality-review.md> [more.md ...]

Exit status: 0 if every parsed table's reported total matches the recomputed
one (or no score table is found), 1 if there is a mismatch.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def clean_cell(cell: str) -> str:
    return cell.strip().strip("*").strip("`").strip()


def first_score(cell: str):
    m = re.match(r"\s*\**\s*([0-5])(?:\D|$)", cell)
    return int(m.group(1)) if m else None


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def iter_tables(lines: list[str]):
    """Yield (caption, header_cells, body_rows) for simple markdown tables."""
    caption = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("### "):
            caption = line.lstrip("# ").strip()
        if line.startswith("|") and not line.startswith("|---"):
            header = split_row(line)
            if i + 1 < len(lines) and re.match(r"^\|?[\s:|-]+\|", lines[i + 1]):
                body = []
                j = i + 2
                while j < len(lines) and lines[j].startswith("|"):
                    body.append(split_row(lines[j]))
                    j += 1
                yield caption, header, body
                i = j
                continue
        i += 1


def analyse_table(caption: str, header: list[str], body: list[list[str]]) -> list[str]:
    out: list[str] = []
    if "权重" not in header:
        return out
    wi = header.index("权重")
    # Deliverable columns: everything right of 权重 whose header names an output.
    score_cols = []
    for idx, name in enumerate(header):
        if idx <= wi:
            continue
        m = re.search(r"\b(01|02|03|10)\b", name)
        if m:
            score_cols.append((idx, m.group(1), name))
    if not score_cols:
        return out

    dimensions: dict[str, int] = {}
    values: dict[str, dict[str, int]] = {d: {} for _, d, _ in score_cols}
    reported: dict[str, str] = {}
    for row in body:
        if len(row) <= wi:
            continue
        rid = clean_cell(row[0])
        m_dim = re.match(r"([A-D][1-3])\b", rid)
        if m_dim:
            dim = m_dim.group(1)
            w = clean_cell(row[wi])
            if not re.fullmatch(r"\d+", w):
                continue
            for ci, d, _ in score_cols:
                if ci < len(row):
                    v = first_score(row[ci])
                    if v is not None:
                        dimensions[dim] = int(w)
                        values[d][dim] = v
        if "总分" in row[0]:
            for ci, d, _ in score_cols:
                if ci < len(row):
                    m = re.search(r"([0-9]+(?:\.[0-9]+)?)", clean_cell(row[ci]))
                    if m:
                        reported[d] = m.group(1)

    if not dimensions:
        return out

    out.append(f"## {caption}")
    for _, d, label in score_cols:
        if len(values[d]) != len(dimensions):
            out.append(f"- {label}: incomplete dimension cells ({len(values[d])}/{len(dimensions)}); skipped")
            continue
        total = sum(dimensions[k] * values[d][k] for k in dimensions) / 5.0
        clusters = {}
        for c in "ABCD":
            part = {k: v for k, v in values[d].items() if k.startswith(c)}
            if part:
                clusters[c] = sum(dimensions[k] * part[k] for k in part) / 5.0
        cluster_txt = " / ".join(f"{c}={clusters[c]:.1f}" for c in "ABCD" if c in clusters)
        rep = reported.get(d)
        status = "OK" if rep and abs(float(rep) - round(total, 1)) < 0.05 else "MISMATCH"
        out.append(f"- {label}: computed {total:.1f} ({cluster_txt}); reported {rep or 'n/a'} -> {status}")
        if status == "MISMATCH":
            out.append(f"  -> {label} is not reproducible; use computed {total:.1f} or fix the cells/report")
    return out


def check_file(path: Path) -> tuple[list[str], bool]:
    lines = path.read_text(encoding="utf-8").splitlines()
    lines_out: list[str] = []
    mismatch = False
    for caption, header, body in iter_tables(lines):
        table_out = analyse_table(caption, header, body)
        lines_out.extend(table_out)
        if any("MISMATCH" in x for x in table_out):
            mismatch = True
    return lines_out, mismatch


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    bad = False
    for name in argv[1:]:
        p = Path(name)
        if not p.exists():
            print(f"missing file: {name}")
            bad = True
            continue
        lines, mismatch = check_file(p)
        if lines:
            print(f"\n# {name}")
            print("\n".join(lines))
        else:
            print(f"\n# {name}: no v1.3 dimension tables found")
        bad = bad or mismatch
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
