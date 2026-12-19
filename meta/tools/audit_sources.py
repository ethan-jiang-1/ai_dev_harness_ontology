#!/usr/bin/env python3
"""Read-only source health, rolling-capacity & deliverable blast-radius report.

Strictly read-only, stdlib-only, no network (CHARTER §5 EX-01 / ADR 0005).

Usage:
    python3 meta/tools/audit_sources.py
    python3 meta/tools/audit_sources.py --today YYYY-MM-DD

Views:
  1. probation 6-month expiry countdown + impacted active E-xx & 20_deliverables/
  2. G3 independence & source-type ceiling audit (owner queue: D11, qcon, standards gate)
  3. Rolling research capacity vs extension-points.md split triggers (30/lane, 12/line)
  4. Route-B context bloat watch on 10_topics/conclusions.md
  5. Deliverable payoff coverage (active E-xx cited by 01/02/03/10 & probation exposure)
"""

from __future__ import annotations

import argparse
import calendar
import datetime as dt
import os
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MATERIAL_LANES = ("standards", "production", "engineering", "conferences")
DELIV_CODES = (
    ("01", "01-capability-status"),
    ("02", "02-engineering-playbook"),
    ("03", "03-mechanism-reference"),
    ("10", "10-production-landscape"),
)


def parse_frontmatter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "-")):
            k, _, v = line.partition(":")
            out[k.strip()] = v.strip().strip('"')
    return out


def add_months(d: dt.date, months: int) -> dt.date:
    idx = d.month - 1 + months
    year = d.year + idx // 12
    month = idx % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return dt.date(year, month, day)


def iter_cards() -> list[Path]:
    cards: list[Path] = []
    cards.extend(sorted((ROOT / "00_src/papers").glob("*/card.md")))
    cards.extend(sorted((ROOT / "00_src/open-source").glob("*/card.md")))
    for lane in MATERIAL_LANES:
        cards.extend(sorted((ROOT / "00_src" / lane).glob("*/*.card.md")))
    return cards


def build_dependency_maps():
    """Map source directory slug -> active E-xx list, and E-xx -> deliverable groups/files."""
    concl_path = ROOT / "10_topics/conclusions.md"
    concl_text = concl_path.read_text(encoding="utf-8")
    active_e: set[str] = set()
    source_to_e: dict[str, set[str]] = defaultdict(set)
    e_rows: list[tuple[str, int, str]] = []

    section = None
    for line in concl_text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        m = re.match(r"^\|\s*(E-\d{2})\s*\|", line)
        if not m:
            continue
        eid = m.group(1)
        e_rows.append((eid, len(line.encode("utf-8")), section or ""))
        if section == "已撤回（源未过准入）" or "| withdrawn |" in line:
            continue
        active_e.add(eid)
        for target in re.findall(r"\]\(\.\./00_src/([^)\s]+)\)", line):
            parts = target.split("/")
            if len(parts) >= 2:
                source_to_e[f"{parts[0]}/{parts[1]}"].add(eid)

    e_to_deliv: dict[str, dict[str, set[str]]] = {eid: defaultdict(set) for eid in active_e}
    for code, dname in DELIV_CODES:
        droot = ROOT / "20_deliverables" / dname
        if not droot.is_dir():
            continue
        for md in sorted(droot.rglob("*.md")):
            txt = md.read_text(encoding="utf-8")
            relp = str(md.relative_to(ROOT))
            for eid in set(re.findall(r"\b(E-\d{2})\b", txt)):
                if eid in e_to_deliv:
                    e_to_deliv[eid][code].add(relp)

    return active_e, source_to_e, e_to_deliv, e_rows, len(concl_text.encode("utf-8"))


def source_key(card_path: Path) -> str:
    rel = card_path.relative_to(ROOT / "00_src")
    return f"{rel.parts[0]}/{rel.parts[1]}"


def deliv_blast(e_ids: set[str], e_to_deliv: dict[str, dict[str, set[str]]]) -> str:
    if not e_ids:
        return "—"
    hits: dict[str, set[str]] = defaultdict(set)
    for eid in e_ids:
        for code, paths in e_to_deliv.get(eid, {}).items():
            hits[code].update(paths)
    if not hits:
        return "0 deliv files"
    return ", ".join(f"{c}:{len(hits[c])}f" for c in ("01", "02", "03", "10") if hits.get(c))


def has_recent_liveness_date(text: str, cutoff_ym: str = "2026-06") -> bool:
    return any(ym >= cutoff_ym for ym in re.findall(r"\b(20\d{2}-(?:0[1-9]|1[0-2]))\b", text))


def print_source_blast(slug: str, source_to_e: dict[str, set[str]]) -> int:
    """Print exact E-xx, 10_topics/, and 20_deliverables/ references to a source slug."""
    needle = slug.strip().lower()
    hits_cards = [
        p for p in iter_cards()
        if needle in str(p.relative_to(ROOT / "00_src")).lower()
    ]
    if not hits_cards:
        print(f"No source matched {slug!r}")
        return 1
    for cp in hits_cards:
        skey = source_key(cp)
        slug_dir = skey.split("/", 1)[1]
        fm = parse_frontmatter(cp.read_text(encoding="utf-8"))
        e_ids = sorted(source_to_e.get(skey, set()))
        print(f"# Blast Radius: `{skey}` (admission={fm.get('admission')}, E={','.join(e_ids) or '—'})")
        topic_hits = []
        deliv_hits = []
        for base_dir, bucket in ((ROOT / "10_topics", topic_hits), (ROOT / "20_deliverables", deliv_hits)):
            for md in sorted(base_dir.rglob("*.md")):
                txt = md.read_text(encoding="utf-8")
                relp = md.relative_to(ROOT)
                matched_lines = [
                    i for i, ln in enumerate(txt.splitlines(), 1)
                    if slug_dir in ln or any(re.search(rf"\b{re.escape(e)}\b", ln) for e in e_ids)
                ]
                if matched_lines:
                    bucket.append((str(relp), matched_lines))
        print(f"- `10_topics/` files impacted: {len(topic_hits)}")
        for rp, lns in topic_hits:
            print(f"  - `{rp}` (L{','.join(map(str, lns[:6]))}{'...' if len(lns) > 6 else ''})")
        print(f"- `20_deliverables/` files impacted: {len(deliv_hits)}")
        for rp, lns in deliv_hits:
            print(f"  - `{rp}` (L{','.join(map(str, lns[:6]))}{'...' if len(lns) > 6 else ''})")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only source health & deliverable blast-radius audit.")
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    parser.add_argument("--source", default=None, help="Inspect exact blast radius for source slug substring.")
    args = parser.parse_args(argv)
    today: dt.date = args.today

    active_e, source_to_e, e_to_deliv, e_rows, concl_bytes = build_dependency_maps()
    if args.source:
        return print_source_blast(args.source, source_to_e)
    cards = iter_cards()

    probation_rows = []
    single_signal_rows = []
    missing_std_gate = []
    std_missing_liveness_date = []
    talk_survey_rows = []
    lane_counts: dict[str, int] = defaultdict(int)

    for cpath in cards:
        rel_src = cpath.relative_to(ROOT / "00_src")
        lane = rel_src.parts[0]
        lane_counts[lane] += 1
        skey = source_key(cpath)
        fm = parse_frontmatter(cpath.read_text(encoding="utf-8"))
        adm = fm.get("admission", "")
        gate = fm.get("gate", "")
        stype = fm.get("source_type", "")
        ie = fm.get("impact_evidence", "")
        # Parse signal keys only in the label prefix before ':' in each ';'-delimited clause
        # (supports "I2+I3: ..." / "I2/I3: ..." while ignoring negative prose disclaimers).
        sigs_set: set[str] = set()
        for clause in re.split(r"[;；]", ie):
            if ":" in clause or "：" in clause:
                prefix = re.split(r"[:：]", clause, maxsplit=1)[0]
                if len(prefix.strip()) <= 20:
                    sigs_set.update(re.findall(r"\bI[1-5]\b", prefix))
        sigs = sorted(sigs_set)
        has_13 = any(s in {"I1", "I2", "I3"} for s in sigs)
        linked_e = sorted(source_to_e.get(skey, set()))
        blast = deliv_blast(set(linked_e), e_to_deliv)

        if adm == "admitted (probation)":
            fa_raw = fm.get("first_admitted", "")
            expiry = add_months(dt.date.fromisoformat(fa_raw), 6) if fa_raw else None
            days_left = (expiry - today).days if expiry else None
            probation_rows.append((expiry.isoformat() if expiry else "MISSING", days_left, skey, ",".join(sigs) or "none", ",".join(linked_e) or "—", blast))
        elif adm == "admitted":
            if lane == "standards":
                if gate != "standard-in-force":
                    missing_std_gate.append((skey, ",".join(sigs) or "none", ",".join(linked_e) or "—", blast))
                if not has_recent_liveness_date(fm.get("liveness", "")):
                    std_missing_liveness_date.append((skey, fm.get("liveness", "MISSING")))
            if lane != "standards" and (len(sigs) < 2 or not has_13):
                single_signal_rows.append((skey, ",".join(sigs) or "none", ",".join(linked_e) or "—", blast))
            if stype in {"talk", "survey"}:
                talk_survey_rows.append((skey, stype, fm.get("reading", ""), ",".join(linked_e) or "—", blast))

    print(f"# Source Health & Deliverable Blast-Radius Report (as of {today.isoformat()})\n")
    print(f"Total cards scanned: {len(cards)} | Active E-xx: {len(active_e)} | Probation: {len(probation_rows)}\n")

    print("## 1. Probation Expiry Countdown & Deliverable Impact")
    print("| Expiry | Days | Source | Signals | Active E-xx | Deliverable Files |")
    print("|---|---:|---|---|---|---|")
    for exp, dleft, skey, sigs, es, blast in sorted(probation_rows, key=lambda r: (r[0], r[2])):
        d_str = str(dleft) if dleft is not None else "n/a"
        print(f"| {exp} | {d_str} | `{skey}` | {sigs} | {es} | {blast} |")

    print("\n## 2. Owner Queue: G3 Independence & Source-Type Ceilings")
    print("### 2a. Non-standard `admitted` cards with <2 I1–I5 signals or missing I1–I3")
    if single_signal_rows:
        for skey, sigs, es, blast in single_signal_rows:
            print(f"- `{skey}` (signals={sigs}) -> E: {es} | Deliverables: {blast}")
    else:
        print("- None")

    print("\n### 2b. `talk`/`survey` cards currently `admitted`")
    if talk_survey_rows:
        for skey, stype, reading, es, blast in talk_survey_rows:
            print(f"- `{skey}` (type={stype}, reading={reading}) -> E: {es} | Deliverables: {blast}")
    else:
        print("- None")

    print("\n### 2c. `standards/` cards missing `gate: standard-in-force` (CHARTER §4.4.1)")
    if missing_std_gate:
        for skey, sigs, es, blast in missing_std_gate:
            print(f"- `{skey}` (signals={sigs}) -> E: {es} | Deliverables: {blast}")
    else:
        print("- None")

    print("\n### 2d. `standards/` cards lacking dated 2026-06+ `liveness` activity evidence")
    if std_missing_liveness_date:
        for skey, lv in std_missing_liveness_date:
            print(f"- `{skey}` (liveness={lv!r})")
    else:
        print("- None")

    print("\n## 3. Rolling Research Capacity (extension-points.md triggers)")
    for lane in ("papers", "open-source", "standards", "production", "engineering", "conferences"):
        n = lane_counts.get(lane, 0)
        flag = " [APPROACHING SPLIT >30]" if n >= 26 else ""
        print(f"- `00_src/{lane}/`: {n} / 30{flag}")
    for line_dir in sorted((ROOT / "10_topics").glob("re-0[1-6]-*")):
        subs = [p for p in line_dir.iterdir() if p.is_dir() and not p.name.startswith("_") and p.name != "runs"]
        flag = " [APPROACHING SPLIT >12]" if len(subs) >= 10 else ""
        print(f"- `10_topics/{line_dir.name}/`: {len(subs)} / 12 subtopics{flag}")

    print("\n## 4. Route-B Context Bloat Watch (`10_topics/conclusions.md`)")
    size_flag = " [NEAR 46KB SINGLE-READ LIMIT]" if concl_bytes >= 42000 else ""
    print(f"- Total size: {concl_bytes} bytes ({concl_bytes / 1024:.1f} KB){size_flag}")
    heavy = sorted((b, eid) for eid, b, sec in e_rows if b > 1400 and sec != "已撤回（源未过准入）")
    if heavy:
        for b, eid in reversed(heavy):
            print(f"- `{eid}`: {b} bytes (>1400B watch)")
    else:
        print("- No active E-xx rows exceed 1400 bytes.")

    print("\n## 5. Deliverable Payoff Coverage (20_deliverables/ vs Active E-xx)")
    prob_sources = {r[2] for r in probation_rows}
    prob_e = {eid for skey in prob_sources for eid in source_to_e.get(skey, set())}
    for code, dname in DELIV_CODES:
        cited = sorted(eid for eid in active_e if len(e_to_deliv[eid].get(code, set())) > 0)
        prob_hit = sorted(eid for eid in cited if eid in prob_e)
        print(f"- `{dname}`: cites {len(cited)}/{len(active_e)} active E-xx; probation-linked E-xx: {len(prob_hit)} ({', '.join(prob_hit) or 'none'})")
    uncited = sorted(eid for eid in active_e if not e_to_deliv[eid])
    print(f"- Uncited active E-xx in 01/02/03/10: {', '.join(uncited) if uncited else 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
