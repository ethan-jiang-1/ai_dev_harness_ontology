#!/usr/bin/env python3
"""Repository self-check for ai_dev_harness_ontology.

Read-only. Run from the repo root:

    python3 meta/tools/check_repo.py

Exit code 0 = pass (no errors and no warnings), 1 = errors or warnings present.

It checks the things a human checklist kept missing:
  * relative links resolve, including the #anchor part
  * frontmatter enums are legal
  * E/Q/C/L ids are defined before use
  * paper directories, manifest rows and card fields agree
  * meta/status/state.md's file count agrees with the filesystem

It deliberately does not judge prose or evidence quality.
"""

from __future__ import annotations

import json
import os
import glob as glob_mod
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
if _TOOLS_DIR not in sys.path:
    sys.path.insert(0, _TOOLS_DIR)
try:
    from quality_score import check_file as quality_check_file
except Exception:  # pragma: no cover - keep the base gate usable if the helper is absent
    quality_check_file = None


STATUS = {"seed", "draft", "stabilized", "superseded"}
SOURCE_TYPE = {"paper", "preprint", "blog", "engineering", "standard", "talk", "survey", "open-source"}
READING = {"未读", "综述级", "摘要级", "精读", "已消化", "已读代码", "已跑通"}
PROVENANCE = {"原文正文", "原文摘要", "综述转述", "未核", "一手代码", "一手文档"}
QUALITY = {"A", "B", "C"}
EXPERIMENT_STATUS = {"未开始", "设计中", "运行中", "已完成", "已放弃"}
DELIVERABLE_STATUS = {"draft", "stable", "frozen"}
SEAM = {"action-gate", "evidence", "checker", "commit-gate", "memory", "determinism", "read-path", "supply", "reasoning", "training", "none"}
EXECUTION_FORM = {"engine", "compiled", "context", "label", "none", "unknown"}
EVIDENCE_ROLE = {"execution-test", "mechanism-only", "harness-evidence", "boundary-ruler", "unclear"}
ADMISSION = {"admitted", "admitted (probation)", "signal", "excluded"}
STANDING = {"normative", "informative"}
PLAN_STATUS = {"active", "completed", "abandoned"}
FRESHNESS_CUTOFF = "2026-06-01"

RAW_PAPER = re.compile(r"^00_src/papers/[^/]+/(paper|references|appendix)\.md$")
SKIP_FRONTMATTER = {"README.md", "AGENTS.md", "GLOSSARY.md", "THESIS.md"}


def rel(path: str) -> str:
    return os.path.relpath(path, ROOT)


def md_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in {".git", ".tmp-venv", ".pi"}]
        for name in filenames:
            if name.endswith(".md"):
                yield os.path.join(dirpath, name)


def strip_code(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def heading_slug(heading: str) -> str:
    """Approximate GitHub's heading anchor slug (CJK kept, punctuation dropped)."""
    h = re.sub(r"`", "", heading)
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
    h = re.sub(r"<[^>]+>", "", h).strip().lower()
    h = re.sub(r"[^\w\u4e00-\u9fff\- ]", "", h)
    return h.replace(" ", "-")


def anchors_for(path: str) -> set[str]:
    """Heading slugs plus explicit <a id="..."> anchors in one markdown file."""
    text = strip_code(open(path, encoding="utf-8").read())
    anchors = set(re.findall(r"""<[^>]*\bid=["']([^"']+)["']""", text))
    seen = Counter()
    for line in text.splitlines():
        if not line.startswith("#"):
            continue
        base = heading_slug(re.sub(r"^#+\s+", "", line))
        n = seen[base]
        anchors.add(base if n == 0 else f"{base}-{n}")
        seen[base] += 1
    return anchors


def parse_frontmatter(text: str):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "-")):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields, text[m.end():]


def scalar(fields, key):
    value = fields.get(key, "").strip()
    if not value or value.startswith("["):
        return None
    return value.split("#")[0].strip()



def caveat_per_segment(line: str, ids: set[str], id_pattern: str, caveat_re) -> bool:
    """Require each sentence/table segment containing a withdrawn id to carry its own caveat.

    Table rows are treated as one segment (their status column is the unit); prose is split
    at sentence boundaries so a caveat in another sentence cannot mask an active reference.
    """
    segments = [line] if line.lstrip().startswith("|") else re.split(r"[。；;]|(?<=[.!?])\s+", line)
    for segment in segments:
        if set(re.findall(id_pattern, segment)) & ids and not caveat_re.search(segment):
            return False
    return True

def main() -> int:
    errors = []
    warnings = []

    files = list(md_files())
    texts = {}
    for path in files:
        try:
            texts[path] = open(path, encoding="utf-8").read()
        except UnicodeDecodeError:
            warnings.append(f"non-utf8: {rel(path)}")

    # 1. relative links (file target + anchor)
    anchor_cache = {}
    for path, text in texts.items():
        body = strip_code(text)
        for m in re.finditer(r"!?\[[^\]]*\]\(([^)\s]+)\)", body):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file_part, _, anchor = target.partition("#")
            anchor = unquote(anchor).strip()
            if file_part:
                resolved = os.path.normpath(os.path.join(os.path.dirname(path), file_part))
                if not os.path.exists(resolved):
                    errors.append(f"broken link: {rel(path)} -> {file_part}")
                    continue
            else:
                resolved = path
            if not anchor or not resolved.endswith(".md") or not os.path.isfile(resolved):
                continue
            if resolved not in anchor_cache:
                anchor_cache[resolved] = anchors_for(resolved)
            if anchor not in anchor_cache[resolved]:
                errors.append(f"broken anchor: {rel(path)} -> {rel(resolved)}#{anchor}")

    # 1b. malformed nested links (botched bulk edit: [[label](url)]([label](url)))
    for path, text in texts.items():
        for lineno, line in enumerate(text.splitlines(), 1):
            if "]([" in line:
                errors.append(f"malformed nested link: {rel(path)}:{lineno}")

    # 2. frontmatter enums
    for path, text in texts.items():
        fields, _ = parse_frontmatter(text)
        if fields is None:
            continue
        name = rel(path)
        status = scalar(fields, "status")
        if status and status not in STATUS:
            errors.append(f"bad status {status!r}: {name}")
        for key, allowed in (
            ("source_type", SOURCE_TYPE),
            ("reading", READING),
            ("provenance", PROVENANCE),
            ("quality", QUALITY),
            ("experiment_status", EXPERIMENT_STATUS),
            ("deliverable_status", DELIVERABLE_STATUS),
            ("seam", SEAM),
            ("execution_form", EXECUTION_FORM),
            ("evidence_role", EVIDENCE_ROLE),
            ("admission", ADMISSION),
            ("standing", STANDING),
            ("plan_status", PLAN_STATUS),
        ):
            value = scalar(fields, key)
            if value and value not in allowed:
                errors.append(f"bad {key} {value!r}: {name}")
        if (
            "updated" not in fields
            and name not in SKIP_FRONTMATTER
            and not name.startswith("meta/templates/")
            and not RAW_PAPER.match(name)
            and not name.startswith("meta/tools/")
        ):
            warnings.append(f"no updated: {name}")

    # 2b. plan_status / workpaper hygiene (ADR 0016)
    active_plans = []
    for path, text in texts.items():
        name = rel(path)
        if re.match(r"^meta/plans/(?!README\.md$)[^/]+\.md$", name):
            fields, _ = parse_frontmatter(text)
            if not fields or not scalar(fields, "plan_status"):
                errors.append(f"plan missing plan_status: {name}")
            if fields and scalar(fields, "status"):
                errors.append(f"plan must use plan_status instead of status: {name}")
            if fields and scalar(fields, "plan_status") == "active":
                active_plans.append(name)
        elif re.match(r"^meta/records/workpapers/[^/]+\.md$", name):
            fields, _ = parse_frontmatter(text)
            if fields and scalar(fields, "plan_status"):
                errors.append(f"workpaper must not carry plan_status: {name}")
    if len(active_plans) > 1:
        errors.append(f"multiple active plans in meta/plans/: {active_plans}")

    # 3. id definitions
    conclusions = texts.get(os.path.join(ROOT, "10_topics/conclusions.md"), "")
    defined_e = set(re.findall(r"\|\s*(E-\d+)\s*\|", conclusions))
    defined_q = set(re.findall(r"\|\s*(Q-\d+)\s*\|", conclusions))
    defined_c = set(re.findall(r"\|\s*(C-\d+)\s*\|", conclusions))
    if not defined_e:
        errors.append("no E ids parsed from 10_topics/conclusions.md")

    defined_l = set()
    for path, text in texts.items():
        if "/claims.md" in path:
            defined_l.update(re.findall(r"\|\s*(\d{2}-L\d+)\s*\|", text))

    MATERIAL_LANES = ("00_src/standards/", "00_src/production/", "00_src/engineering/", "00_src/conferences/")
    for path, text in texts.items():
        name = rel(path)
        if RAW_PAPER.match(name) or name.startswith(MATERIAL_LANES) or name.startswith("meta/tools/"):
            continue
        for eid in set(re.findall(r"\bE-\d{2}\b", text)):
            if eid not in defined_e:
                errors.append(f"undefined {eid}: {name}")
        for qid in set(re.findall(r"\bQ-\d{2}\b", text)):
            if qid not in defined_q:
                errors.append(f"undefined {qid}: {name}")
        for cid in set(re.findall(r"\bC-\d{2}\b", text)):
            if cid not in defined_c:
                errors.append(f"undefined {cid}: {name}")
        for lid in set(re.findall(r"\b(\d{2}-L\d+)\b", text)):
            if lid not in defined_l:
                errors.append(f"undefined {lid}: {name}")

    # 4. paper inventory
    papers_dir = os.path.join(ROOT, "00_src/papers")
    paper_dirs = sorted(
        d for d in os.listdir(papers_dir)
        if os.path.isdir(os.path.join(papers_dir, d)) and not d.startswith("_")
    )
    for d in paper_dirs:
        base = os.path.join(papers_dir, d)
        required = ["card.md", "digest.md", "paper.md", "references.md", "appendix.md"]
        for name in required:
            if not os.path.exists(os.path.join(base, name)):
                errors.append(f"missing {name}: 00_src/papers/{d}")
        if not any(f.endswith(".pdf") for f in os.listdir(base)):
            errors.append(f"missing pdf: 00_src/papers/{d}")
        card_path = os.path.join(base, "card.md")
        if not os.path.exists(card_path):
            continue
        card, _ = parse_frontmatter(open(card_path, encoding="utf-8").read())
        if card:
            if scalar(card, "home") and scalar(card, "home") not in {
                "10_topics/re-01-constraint", "10_topics/re-02-judgment", "10_topics/re-03-knowledge",
                "10_topics/re-04-state", "10_topics/re-05-produce", "10_topics/re-06-measure",
            }:
                errors.append(f"bad home {scalar(card, 'home')!r}: 00_src/papers/{d}/card.md")
            home = scalar(card, "home")
            # also_supports is a simple inline list; strip the bracketed prefix
            raw = card.get("also_supports", "").strip("[] ")
            subs = [x.strip("'\" ") for x in raw.split(",") if x.strip("'\" ")]
            for sub in ([scalar(card, "subtopic")] if scalar(card, "subtopic") else []) + subs:
                if home and sub and not os.path.exists(os.path.join(ROOT, home, sub, "README.md")):
                    errors.append(f"unknown subtopic {sub!r}: 00_src/papers/{d}/card.md")
            if not scalar(card, "subtopic"):
                warnings.append(f"no subtopic: 00_src/papers/{d}/card.md")
            if scalar(card, "admission") and scalar(card, "admission").startswith("admitted"):
                published = scalar(card, "published")
                if not published or published < FRESHNESS_CUTOFF:
                    errors.append(f"stale admitted source (published {published!r}): 00_src/papers/{d}/card.md")
                if not scalar(card, "impact_evidence"):
                    errors.append(f"admitted without impact_evidence: 00_src/papers/{d}/card.md")

    # 4b. evidence role / execution form coverage
    role_counts = Counter()
    form_counts = Counter()
    for d in paper_dirs:
        card_path = os.path.join(papers_dir, d, "card.md")
        if not os.path.exists(card_path):
            continue
        card, _ = parse_frontmatter(open(card_path, encoding="utf-8").read())
        if not card:
            errors.append(f"no frontmatter: 00_src/papers/{d}/card.md")
            continue
        for key in ("evidence_role", "execution_form"):
            value = scalar(card, key)
            if not value:
                errors.append(f"missing {key}: 00_src/papers/{d}/card.md")
        if scalar(card, "evidence_role") in EVIDENCE_ROLE:
            role_counts[scalar(card, "evidence_role")] += 1
        if scalar(card, "execution_form") in EXECUTION_FORM:
            form_counts[scalar(card, "execution_form")] += 1

    # 4b-2. active conclusion rows must carry a 做法 sentence + a practice link (route B)
    sec = None
    for line in conclusions.splitlines():
        if line.startswith("## "):
            sec = line[3:].strip()
            continue
        m = re.match(r"\|\s*(E-\d+)\s*\|", line)
        if not m or sec == "已撤回（源未过准入）" or "| withdrawn |" in line:
            continue
        eid = m.group(1)
        if "**做法" not in line:
            errors.append(f"{eid} has no **做法 sentence (route B: E is an index, practice must be one line)")
        targets = re.findall(r"\]\(([^)\s]+)\)", line)
        if not any(
            re.search(r"(?:mechanism|read-path|execution-forms|output-validation|consumability)\.md", target)
            for target in targets
        ):
            errors.append(f"{eid} has no practice link (route B: point at mechanism where steps/params/stop live)")

    # 4c. every deliverable has a SCOPE.md positioning contract (ADR 0014)
    deliv_dir = os.path.join(ROOT, "20_deliverables")
    for d in sorted(os.listdir(deliv_dir)):
        base = os.path.join(deliv_dir, d)
        if os.path.isdir(base) and re.match(r"^\d{2}-", d):
            if not os.path.exists(os.path.join(base, "SCOPE.md")):
                errors.append(f"missing SCOPE.md: 20_deliverables/{d}")
            if not os.path.exists(os.path.join(base, "README.md")):
                errors.append(f"missing README.md: 20_deliverables/{d}")

    # 4d. thin pages declared by school README must self-mark
    for school in sorted(glob_mod.glob(os.path.join(ROOT, "10_topics", "*", "README.md"))):
        if os.path.basename(os.path.dirname(school)).startswith("_"):
            continue
        text = open(school, encoding="utf-8").read()
        m = re.search(r"\*\*薄页（<2 篇独立来源）\*\*：(.+)", text)
        if not m:
            continue
        for name in re.findall(r"([a-z][a-z0-9-]+)（", m.group(1)):
            page = os.path.join(os.path.dirname(school), name, "README.md")
            if not os.path.exists(page):
                warnings.append(f"thin-page list names missing dir: {name} ({os.path.relpath(school, ROOT)})")
                continue
            if "薄页（<2 篇独立来源）" not in open(page, encoding="utf-8").read():
                warnings.append(f"thin page not self-marked: 10_topics/{os.path.basename(os.path.dirname(school))}/{name}/README.md")

    # 5. manifest coverage
    manifest = os.path.join(papers_dir, "manifest.md")
    if os.path.exists(manifest):
        rows = re.findall(r"^\|\s*\d+\s*\|\s*admitted[^|]*\|\s*(\d{4}\.\d{4,5})\s*\|", open(manifest, encoding="utf-8").read(), re.M)
        if len(rows) != len(paper_dirs):
            errors.append(f"manifest rows: expected {len(paper_dirs)}, found {len(rows)}")
        admission_col = "准入" in open(manifest, encoding="utf-8").read()
        if not admission_col:
            errors.append("manifest has no 准入 column")

    # 6. open-source inventory
    oss_dir = os.path.join(ROOT, "00_src/open-source")
    oss_projects = sorted(
        d for d in os.listdir(oss_dir)
        if os.path.isdir(os.path.join(oss_dir, d)) and not d.startswith("_")
    )
    for d in oss_projects:
        base = os.path.join(oss_dir, d)
        for name in ("card.md", "digest.md"):
            if not os.path.exists(os.path.join(base, name)):
                errors.append(f"missing {name}: 00_src/open-source/{d}")
        card, _ = parse_frontmatter(open(os.path.join(base, "card.md"), encoding="utf-8").read())
        if card and not scalar(card, "commit"):
            errors.append(f"no commit pin: 00_src/open-source/{d}/card.md")
        if card:
            last_push = scalar(card, "last_push")
            if not last_push or last_push < FRESHNESS_CUTOFF:
                errors.append(f"stale open-source (last_push {last_push!r}): 00_src/open-source/{d}/card.md")
            for key in ("evidence_role", "execution_form", "seam"):
                if not scalar(card, key):
                    errors.append(f"missing {key}: 00_src/open-source/{d}/card.md")
            if scalar(card, "evidence_role") in EVIDENCE_ROLE:
                role_counts[scalar(card, "evidence_role")] += 1
            if scalar(card, "execution_form") in EXECUTION_FORM:
                form_counts[scalar(card, "execution_form")] += 1

    # 6b. open-source README table agrees with card seam
    oss_readme = os.path.join(oss_dir, "README.md")
    if os.path.exists(oss_readme):
        readme = open(oss_readme, encoding="utf-8").read()
        for d in oss_projects:
            card, _ = parse_frontmatter(open(os.path.join(oss_dir, d, "card.md"), encoding="utf-8").read())
            if not card:
                continue
            repo = scalar(card, "repo")
            seam = scalar(card, "seam")
            if not repo or not seam:
                continue
            for line in readme.splitlines():
                if f"github.com/{repo}" in line and line.startswith("|"):
                    cells = [c.strip() for c in line.split("|")]
                    if len(cells) > 4 and seam not in cells[4]:
                        errors.append(f"README seam mismatch: {repo} card={seam} table={cells[4]!r}")

    # 6c. material-card lanes gate fields (CHARTER §4: standards / production / engineering / conferences)
    material_lane_dirs = [os.path.join(ROOT, d.rstrip("/")) for d in MATERIAL_LANES]
    for lane_dir in material_lane_dirs:
        if not os.path.isdir(lane_dir):
            continue
        for dirpath, _, filenames in os.walk(lane_dir):
            for fname in sorted(filenames):
                if not fname.endswith(".card.md"):
                    continue
                cpath = os.path.join(dirpath, fname)
                card, _ = parse_frontmatter(open(cpath, encoding="utf-8").read())
                if not card:
                    errors.append(f"missing frontmatter: {rel(cpath)}")
                    continue
                adm = scalar(card, "admission")
                if adm not in ADMISSION:
                    errors.append(f"invalid or missing admission {adm!r}: {rel(cpath)}")
                elif adm in {"admitted", "admitted (probation)"}:
                    for key in ("gate_checked", "liveness", "provenance_type", "impact_evidence"):
                        if not scalar(card, key):
                            errors.append(f"missing {key} in admitted card: {rel(cpath)}")
                standing = scalar(card, "standing")
                if standing and standing not in {"normative", "informative"}:
                    errors.append(f"invalid standing {standing!r}: {rel(cpath)}")

    src_manifest_path = os.path.join(ROOT, "00_src/manifest.md")
    if src_manifest_path in texts:
        for line in texts[src_manifest_path].splitlines():
            if not re.match(r"^\|\s*`(?:standards|production|engineering|conferences)`\s*\|", line):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 7:
                continue
            manifest_adm = cells[4].strip("`")
            m_card = re.search(r"\[card\]\(([^)]+)\)", cells[6])
            if not m_card:
                errors.append(f"00_src/manifest.md card row missing [card] link: {cells[1]}")
                continue
            card_path = os.path.normpath(os.path.join(os.path.dirname(src_manifest_path), m_card.group(1)))
            card_text = texts.get(card_path)
            if card_text is None:
                errors.append(f"00_src/manifest.md card link not found: {m_card.group(1)}")
                continue
            card_fm, _ = parse_frontmatter(card_text)
            card_adm = scalar(card_fm, "admission") if card_fm else None
            if card_adm != manifest_adm:
                errors.append(
                    f"00_src/manifest.md admission {manifest_adm!r} != card admission {card_adm!r}: {rel(card_path)}"
                )

    # 6d. 00_src/manifest.md lane/total counts agree with filesystem; if the README
    # keeps a summary line it must match too (the README normally points at manifest/state).
    lane_actual = {
        "papers/": len(paper_dirs),
        "open-source/": len(oss_projects),
    }
    for lane_rel in MATERIAL_LANES:
        lane_abs = os.path.join(ROOT, lane_rel.rstrip("/"))
        lane_key = lane_rel.split("/", 1)[1]
        lane_actual[lane_key] = (
            sum(
                1 for _, _, fs in os.walk(lane_abs)
                for f in fs if f.endswith(".card.md")
            )
            if os.path.isdir(lane_abs)
            else 0
        )
    actual_mat_cards = sum(lane_actual[k] for k in ("standards/", "production/", "engineering/", "conferences/"))
    actual_src_total = sum(lane_actual.values())

    src_manifest_path = os.path.join(ROOT, "00_src/manifest.md")
    if src_manifest_path in texts:
        sm_txt = texts[src_manifest_path]
        for lkey, expected_n in lane_actual.items():
            m_row = re.search(rf"^\|\s*`{re.escape(lkey)}`\s*\|\s*(\d+)\s*\|", sm_txt, re.M)
            if not m_row:
                errors.append(f"00_src/manifest.md missing lane row for `{lkey}`")
            elif int(m_row.group(1)) != expected_n:
                errors.append(f"00_src/manifest.md `{lkey}` count {m_row.group(1)} != actual {expected_n}")
        m_tot = re.search(r"6\s*条\s*lane\s*/\s*(\d+)\s*份在库材料", sm_txt)
        if not m_tot:
            warnings.append("00_src/manifest.md missing '6 条 lane / <N> 份在库材料' total")
        elif int(m_tot.group(1)) != actual_src_total:
            errors.append(f"00_src/manifest.md total {m_tot.group(1)} != actual {actual_src_total}")
        m_mat_sec = re.search(r"## 2\. 四条材料卡 Lane 逐项台账（(\d+)\s*张", sm_txt)
        if m_mat_sec and int(m_mat_sec.group(1)) != actual_mat_cards:
            errors.append(f"00_src/manifest.md §2 header count {m_mat_sec.group(1)} != actual {actual_mat_cards}")
        mat_rows = re.findall(r"^\|\s*`(?:standards|production|engineering|conferences)`\s*\|", sm_txt, re.M)
        if len(mat_rows) != actual_mat_cards:
            errors.append(f"00_src/manifest.md §2 table rows {len(mat_rows)} != actual {actual_mat_cards}")

    src_readme_path = os.path.join(ROOT, "00_src/README.md")
    if src_readme_path in texts:
        sr_txt = re.sub(r"[*`]", "", texts[src_readme_path])
        m_sr = re.search(r"(\d+)\s*篇论文\s*\+\s*(\d+)\s*开源\s*\+\s*(\d+)\s*材料卡（(\d+)\s*份）", sr_txt)
        if m_sr:
            sr_p, sr_o, sr_m, sr_t = map(int, m_sr.groups())
            if (sr_p, sr_o, sr_m, sr_t) != (len(paper_dirs), len(oss_projects), actual_mat_cards, actual_src_total):
                errors.append(
                    f"00_src/README.md summary counts ({sr_p}+{sr_o}+{sr_m}={sr_t}) != actual "
                    f"({len(paper_dirs)}+{len(oss_projects)}+{actual_mat_cards}={actual_src_total})"
                )

    # 7. conclusion level counts (section based; rows do not repeat the level)
    counts = Counter()
    section = None
    for line in conclusions.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        m = re.match(r"\|\s*(E-\d+)\s*\|", line)
        if m and "| withdrawn |" in line:
            continue
        if m and section in {"已核（一手原文摘要）", "已核（代码）", "推测（未核原文）", "存疑", "冲突"}:
            key = {"已核（一手原文摘要）": "已核", "已核（代码）": "已核", "推测（未核原文）": "推测"}.get(section, section)
            counts[key] += 1

    # 7a. withdrawn conclusions must not carry weight for live rows (grades follow evidence)
    withdrawn = set()
    for line in conclusions.splitlines():
        m = re.match(r"\|\s*(E-\d+)\s*\|", line)
        if m and "| withdrawn |" in line:
            withdrawn.add(m.group(1))
    section = None
    for line in conclusions.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section == "已撤回（源未过准入）" or not line.startswith("|"):
            continue
        m = re.match(r"\|\s*([EQLC]-\d+)\s*\|", line)
        if not m:
            continue
        hit = [w for w in withdrawn if w in line]
        if hit and not re.search(r"已撤回|撤回|作历史|withdrawn|待新源", line):
            warnings.append(f"{m.group(1)} cites withdrawn {sorted(hit)} as support (10_topics/conclusions.md)")

    # 7b. state.md is the single authoritative count; keep it equal to the tree
    state_path = os.path.join(ROOT, "meta/status/state.md")
    state_text = texts.get(state_path, "")
    if os.path.exists(state_path):
        state_match = re.search(r"\|\s*最后自检\s*\|[^\n]*?(\d+)\s*个\s*md", state_text)
        if not state_match:
            warnings.append("meta/status/state.md has no '最后自检 ... <N> 个 md' row")
        elif int(state_match.group(1)) != len(files):
            errors.append(f"meta/state md count {state_match.group(1)} != actual {len(files)}")

        web_cards = sum(
            1 for lane_dir in material_lane_dirs if os.path.isdir(lane_dir)
            for _, _, fs in os.walk(lane_dir)
            for f in fs if f.endswith(".card.md")
        )
        for label, pattern, actual in (
            ("papers", r"\|\s*论文\s*\|\s*(\d+)\s*个目录", len(paper_dirs)),
            ("open-source", r"\|\s*开源\s*\|\s*(\d+)\s*个项目", len(oss_projects)),
            ("material cards", r"\|\s*材料卡\s*\|\s*(\d+)\s*张", web_cards),
        ):
            m = re.search(pattern, state_text)
            if not m:
                warnings.append(f"meta/status/state.md has no {label} count row")
            elif int(m.group(1)) != actual:
                errors.append(f"meta/state {label} count {m.group(1)} != actual {actual}")

        forms = re.search(
            r"\|\s*执行形态[^|]*\|\s*engine (\d+) / compiled (\d+) / context (\d+) / label (\d+) / none (\d+)",
            state_text,
        )
        if not forms:
            warnings.append("meta/status/state.md has no execution_form distribution row")
        else:
            got = dict(zip(("engine", "compiled", "context", "label", "none"), map(int, forms.groups())))
            for key, value in got.items():
                if form_counts.get(key, 0) != value:
                    errors.append(f"meta/state execution_form {key}={value} != actual {form_counts.get(key, 0)}")
            if sum(got.values()) != sum(form_counts.values()):
                errors.append(f"meta/state execution_form total {sum(got.values())} != actual {sum(form_counts.values())}")

        state_concl = re.search(
            r"\|\s*结论\s*\|[^\n]*?(\d+)\s*已核原文\s*\+\s*(\d+)\s*已核代码\s*\+\s*(\d+)\s*推测[^\n]*?(\d+)\s*已撤回",
            re.sub(r"\*", "", state_text),
        )
        if not state_concl:
            warnings.append("meta/status/state.md has no parseable 结论 count row")
        else:
            st_orig, st_code, st_spec, st_withdrawn = map(int, state_concl.groups())
            if counts["已核"] != st_orig + st_code or counts["推测"] != st_spec:
                errors.append(
                    f"meta/state conclusion counts ({st_orig}+{st_code} 已核, {st_spec} 推测) != actual {dict(counts)}"
                )
            if len(withdrawn) != st_withdrawn:
                errors.append(f"meta/state withdrawn E count {st_withdrawn} != actual {len(withdrawn)}")

    # 9. object registry (10_topics/objects.md): warn-only
    objects_path = os.path.join(ROOT, "10_topics/objects.md")
    object_ids = set()
    object_counts = Counter()
    if os.path.exists(objects_path):
        heading_cache = {}

        def heading_slugs(path):
            if path not in heading_cache:
                try:
                    text = open(path, encoding="utf-8").read()
                except OSError:
                    heading_cache[path] = set()
                else:
                    text = strip_code(text)
                    slugs = set(re.findall(r"""<[^>]*\bid=["']([^"']+)["']""", text))
                    for line in text.splitlines():
                        if line.startswith("#"):
                            h = re.sub(r"^#+\s+", "", line).strip().lower()
                            h = re.sub(r"[^\w\u4e00-\u9fff \-]", "", h)
                            slugs.add(h.replace(" ", "-"))
                    heading_cache[path] = slugs
            return heading_cache[path]

        for line in open(objects_path, encoding="utf-8"):
            m = re.match(r"\|\s*(O-[CFTMNRP]\d\d)\s*\|", line)
            if not m:
                continue
            oid = m.group(1)
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 9:
                warnings.append(f"object row too short: {oid}")
                continue
            if oid in object_ids:
                warnings.append(f"duplicate object id: {oid}")
            object_ids.add(oid)
            _, claim, value, address, domain, prov, hardness, falsifier, feeds = cells[:9]
            for name, val in (("claim", claim), ("value", value), ("address", address),
                              ("domain", domain), ("provenance", prov), ("falsifier", falsifier),
                              ("feeds", feeds)):
                if not val:
                    warnings.append(f"object {oid}: empty {name}")
            if hardness not in {"H1", "H2", "H3"}:
                warnings.append(f"object {oid}: bad hardness {hardness!r}")
            object_counts[hardness] += 1
            am = re.search(r"([^\s（]+?\.md)#([^\s（）]+)", address)
            if am:
                path, anchor = am.group(1), am.group(2)
                target = os.path.normpath(os.path.join(ROOT, path))
                if not os.path.exists(target):
                    warnings.append(f"object {oid}: missing address file {path}")
                elif anchor not in heading_slugs(target):
                    warnings.append(f"object {oid}: missing anchor #{anchor} in {path}")

        # references anywhere in markdown
        for path, text in texts.items():
            name = rel(path)
            if name == os.path.join("10_topics", "objects.md"):
                continue
            for oid in set(re.findall(r"\b(O-[CFTMNRP]\d\d)\b", text)):
                if oid not in object_ids:
                    warnings.append(f"undefined {oid}: {name}")

        state_objects = re.search(r"\|\s*硬对象\s*\|\s*(\d+)", state_text)
        if not state_objects:
            warnings.append("meta/status/state.md has no 硬对象 count row")
        elif int(state_objects.group(1)) != len(object_ids):
            errors.append(f"meta/state object count {state_objects.group(1)} != actual {len(object_ids)}")

    # 10. fresh-agent hygiene: blacklist re-entry, dead 00_src/ backtick paths, uncaveated withdrawn E-xx
    excl_path = os.path.join(ROOT, "meta/rules/excluded-sources.md")
    excl_ids: set[str] = set()
    excl_name_res: list[tuple[str, re.Pattern[str]]] = []
    excl_live_contradiction_res: list[tuple[str, re.Pattern[str]]] = []
    if os.path.exists(excl_path):
        excl_txt = open(excl_path, encoding="utf-8").read()
        excl_ids = set(re.findall(r"^\|\s*(\d{4}\.\d{4,5})\b", excl_txt, re.M))
        for pdir in paper_dirs:
            pid = pdir.split("-", 1)[0]
            if pid in excl_ids:
                errors.append(f"blacklisted paper dir present in 00_src/papers/: {pdir}")
        seen_excl_names: set[str] = set()
        for m_p in re.finditer(r"^\|\s*\d{4}\.\d{4,5}\s+([^|]+?)\s*\|", excl_txt, re.M):
            nm = m_p.group(1).strip()
            if (nm == "Ontology Catch" or (" " not in nm and len(nm) >= 4)) and nm not in seen_excl_names:
                seen_excl_names.add(nm)
                excl_name_res.append((nm, re.compile(rf"(?<![A-Za-z0-9_-]){re.escape(nm)}(?![A-Za-z0-9_-])")))
        for m_o in re.finditer(r"^\|\s*[A-Za-z0-9_-]+/([A-Za-z0-9_-]+)\s*\|", excl_txt, re.M):
            slug = m_o.group(1).strip()
            if slug and slug not in seen_excl_names:
                seen_excl_names.add(slug)
                excl_name_res.append((slug, re.compile(rf"(?<![A-Za-z0-9_-]){re.escape(slug)}(?![A-Za-z0-9_-])")))
        for raw_nm in ("Kirrane 2020", "老刘说NLP"):
            if raw_nm in excl_txt and raw_nm not in seen_excl_names:
                seen_excl_names.add(raw_nm)
                excl_name_res.append((raw_nm, re.compile(re.escape(raw_nm))))
        if re.search(r"^\|\s*ALCE\s*\|", excl_txt, re.M) and "ALCE" not in seen_excl_names:
            seen_excl_names.add("ALCE")
            excl_name_res.append(("ALCE", re.compile(r"\bALCE\b")))
        for nm, _ in excl_name_res:
            pat = re.compile(
                rf"(?<![A-Za-z0-9_-]){re.escape(nm)}(?:（[^）]{{0,24}}）|\([^)]{{0,24}}\))?"
                rf"\s*(?:当前为|目前为|仍为|处于)\s*`?(?:probation|admitted)`?"
                rf"|^\|\s*{re.escape(nm)}[^|]*\|\s*吸收\s*\|"
            )
            excl_live_contradiction_res.append((nm, pat))

    for path, text in texts.items():
        name = rel(path)
        if not (name.startswith("10_topics/") or name.startswith("20_deliverables/")):
            continue
        if "/records/workpapers/" in name or "/_plans/" in name or "/runs/" in name:
            continue
        cleaned = strip_code(text)
        for raw_target in re.findall(r"`(00_src/(?:papers|open-source|standards|production|engineering|conferences|web)/[^`\s]+?)`", cleaned):
            if any(ch in raw_target for ch in "{}*<>") or "..." in raw_target:
                continue
            target_path = raw_target.split("#", 1)[0].rstrip(".,;:)")
            if not os.path.exists(os.path.join(ROOT, target_path)):
                errors.append(f"dead 00_src backtick path `{raw_target}` in {name}")

    caveat_re = re.compile(
        r"已撤回|撤回|withdrawn|作历史|历史|W-\d|移出|待新源|不再作|停用|停摆|不可用|降为|原锚|原\s*E-|原\s*O-|重找|清除|淘汰|清退|已剔除|黑名单|tombstone|excluded|未过"
    )
    withdrawn_l = set()
    for path, text in texts.items():
        if re.match(r"^10_topics/re-0[1-6]-[^/]+/claims\.md$", rel(path)):
            for line in text.splitlines():
                m = re.match(r"^\|\s*(0[1-6]-L\d+)\s*\|[^|]*\|\s*(withdrawn|已撤回)\b", line)
                if m:
                    withdrawn_l.add(m.group(1))

    withdrawn_o = set()
    obj_path = os.path.join(ROOT, "10_topics/objects.md")
    if obj_path in texts:
        for line in texts[obj_path].splitlines():
            m = re.match(r"^\|\s*(O-[A-Z]\d{2})\s*\|\s*（已撤回）", line)
            if m:
                withdrawn_o.add(m.group(1))

    for d in paper_dirs:
        pcard = os.path.join(ROOT, "00_src/papers", d, "card.md")
        if pcard in texts:
            fm, _ = parse_frontmatter(texts[pcard])
            for k in ("admission", "gate_checked", "impact_evidence", "liveness", "provenance_type"):
                if not fm.get(k):
                    errors.append(f"paper card missing {k}: 00_src/papers/{d}/card.md")
    for proj in oss_projects:
        ocard = os.path.join(ROOT, "00_src/open-source", proj, "card.md")
        if ocard in texts:
            fm, _ = parse_frontmatter(texts[ocard])
            for k in ("admission", "gate_checked", "impact_evidence", "liveness", "provenance_type"):
                if not fm.get(k):
                    errors.append(f"oss card missing {k}: 00_src/open-source/{proj}/card.md")

    # D9 auditability: every probation card must carry an immutable first admission date.
    for path, text in texts.items():
        name = rel(path)
        if not (name.startswith("00_src/") and (name.endswith("card.md") or name.endswith(".card.md"))):
            continue
        fm, _ = parse_frontmatter(text)
        if fm.get("admission") == "admitted (probation)":
            fa = scalar(fm, "first_admitted")
            gc = scalar(fm, "gate_checked")
            if not fa:
                errors.append(f"probation card missing first_admitted: {name}")
            elif gc and str(fa) > str(gc):
                errors.append(f"probation first_admitted later than gate_checked: {name}")

    skip_e_guard = {
        "10_topics/conclusions.md",
        "10_topics/evidence-anchors.md",
        "10_topics/objects.md",
        "meta/rules/excluded-sources.md",
    }
    for path, text in texts.items():
        name = rel(path)
        if name in skip_e_guard:
            continue
        is_work_or_data = any(s in name for s in ("/records/workpapers/", "/_plans/", "/runs/", "/03-data/"))
        if is_work_or_data:
            continue
        is_w_ledger = any(s in name for s in ("/02-reference/02-canonical.md", "/04-appendices/06-canonical.md", "/04-evidence/01-ledger.md"))
        is_active_scope = (
            name in {"THESIS.md", "AGENTS.md", "README.md", "meta/workflow/loading.md"}
            or name.startswith("10_topics/")
            or name.startswith("20_deliverables/")
        )
        if not is_active_scope:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            if not is_w_ledger:
                hits = sorted(set(re.findall(r"\b(E-\d+)\b", line)) & withdrawn)
                if hits and not caveat_per_segment(line, withdrawn, r"\b(E-\d+)\b", caveat_re):
                    errors.append(f"uncaveated withdrawn {hits} in {name}:{lineno}")
                if "有效主力" in line:
                    active_part = re.split(r"[（(]", line, maxsplit=1)[0]
                    bad_active = sorted(set(re.findall(r"\b(E-\d+)\b", active_part)) & withdrawn)
                    if bad_active:
                        errors.append(f"withdrawn {bad_active} listed as 有效主力 in {name}:{lineno}")
                hits_l = sorted(set(re.findall(r"\b(0[1-6]-L\d+)\b", line)) & withdrawn_l)
                if hits_l and not caveat_per_segment(line, withdrawn_l, r"\b(0[1-6]-L\d+)\b", caveat_re):
                    errors.append(f"uncaveated withdrawn {hits_l} in {name}:{lineno}")
                if name.startswith("20_deliverables/") and withdrawn_o:
                    hits_o = sorted(set(re.findall(r"\b(O-[A-Z]\d{2})\b", line)) & withdrawn_o)
                    if hits_o and not caveat_per_segment(line, withdrawn_o, r"\b(O-[A-Z]\d{2})\b", caveat_re):
                        errors.append(f"uncaveated withdrawn {hits_o} in {name}:{lineno}")
            if os.path.exists(excl_path):
                bad_ids = [pid for pid in sorted(excl_ids) if pid in line]
                if bad_ids and not caveat_re.search(line):
                    errors.append(f"uncaveated blacklisted id {bad_ids} in {name}:{lineno}")
                if name.startswith("20_deliverables/"):
                    for nm, nre in excl_name_res:
                        if nre.search(line) and not caveat_re.search(line):
                            errors.append(f"uncaveated blacklisted source {nm!r} in {name}:{lineno}")
                for nm, lre in excl_live_contradiction_res:
                    if lre.search(line):
                        errors.append(f"blacklisted source {nm!r} marked as live/absorbed in {name}:{lineno}")

    # 11. SVG XML validity, broken/orphan refs, and staleness (ADR 0005 read-only)
    deliv_root = os.path.join(ROOT, "20_deliverables")
    all_svgs = set()
    for dirpath, _, filenames in os.walk(deliv_root):
        for fname in sorted(filenames):
            if not fname.endswith(".svg"):
                continue
            spath = os.path.join(dirpath, fname)
            all_svgs.add(os.path.normpath(spath))
            try:
                ET.parse(spath)
            except ET.ParseError as exc:
                errors.append(f"invalid svg xml: {rel(spath)}: {exc}")
            stext = open(spath, encoding="utf-8").read()
            srel = rel(spath)
            if srel.endswith("01-capability-map.svg") and ("B=5" in stext or "gap=3" in stext):
                warnings.append(f"stale svg (01 counts outdated): {srel}")
            if srel.endswith("02-recipes-map.svg") and ("R9 无实现" in stext or "R9 落盘前（设计）" in stext):
                warnings.append(f"stale svg (02 R9 outdated): {srel}")
            if srel.endswith("03-six-positions.svg") and "设计，无实现" in stext:
                warnings.append(f"stale svg (03 commit outdated): {srel}")
            if srel.endswith("three-layers.svg") and "三份交付物" in stext and "10-production-landscape" not in stext and "10 落地" not in stext:
                warnings.append(f"stale svg (missing 10): {srel}")
            if (srel.endswith("10-map.svg") or srel.endswith("evidence-ledger.svg")) and "5 条 A 类" in stext:
                warnings.append(f"stale svg (10 A-class 5 vs 8): {srel}")

    referenced_svgs = set()
    svg_ref_re = re.compile(r"""(?:!\[[^\]]*\]\(([^)\s]+\.svg)\)|<img\b[^>]*\bsrc=["']([^"']+\.svg)["'])""")
    md_svg_link_re = re.compile(r"""(?<!!)\[[^\]]*\]\(([^)\s]+\.svg)\)""")
    deliverable_dirs = {
        "01-capability-status",
        "02-engineering-playbook",
        "03-mechanism-reference",
        "10-production-landscape",
    }
    for path, text in texts.items():
        name = rel(path)
        if not name.startswith("20_deliverables/") or "/records/workpapers/" in name:
            continue
        parts = name.split("/")
        local_deliv = parts[1] if len(parts) > 2 and parts[1] in deliverable_dirs else None
        expected_fig_prefix = (
            os.path.normpath(os.path.join(deliv_root, local_deliv, "_figures")) + os.sep
            if local_deliv
            else None
        )
        cleaned_svg_text = strip_code(text)
        for m in svg_ref_re.finditer(cleaned_svg_text):
            target = m.group(1) or m.group(2)
            if target.startswith(("http://", "https://")):
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
            if not os.path.exists(resolved):
                errors.append(f"broken svg ref: {name} -> {target}")
            else:
                referenced_svgs.add(resolved)
                if expected_fig_prefix and not resolved.startswith(expected_fig_prefix):
                    errors.append(
                        f"cross-deliverable svg ref (violates deliverable self-containment): {name} -> {target}"
                    )
        if expected_fig_prefix:
            for m in md_svg_link_re.finditer(cleaned_svg_text):
                target = m.group(1)
                if target.startswith(("http://", "https://")):
                    continue
                resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
                if not resolved.startswith(expected_fig_prefix):
                    errors.append(
                        f"cross-deliverable svg link (violates deliverable self-containment): {name} -> {target}"
                    )
    for spath in sorted(all_svgs - referenced_svgs):
        warnings.append(f"orphan svg (unreferenced): {rel(spath)}")
    for req_page in (
        "20_deliverables/START.md",
        "20_deliverables/01-capability-status/01-chapters/01-overview.md",
        "20_deliverables/02-engineering-playbook/01-chapters/01-overview.md",
        "20_deliverables/03-mechanism-reference/01-chapters/01-overview.md",
        "20_deliverables/10-production-landscape/01-chapters/01-overview.md",
    ):
        rp_abs = os.path.join(ROOT, req_page)
        if rp_abs in texts and not svg_ref_re.search(strip_code(texts[rp_abs])):
            warnings.append(f"missing landing visual SVG (图文并茂 gate): {req_page}")

    # 12. state.md full-field verification (L total, probation breakdowns, 01/02/10 counts)
    if os.path.exists(state_path):
        state_plain = re.sub(r"[`*]", "", state_text)
        m_l = re.search(r"\|\s*局部判断\s*\|\s*(\d+)\s*条\s*L", state_plain)
        if not m_l:
            warnings.append("meta/status/state.md has no parseable 局部判断 L count")
        elif int(m_l.group(1)) != len(defined_l):
            errors.append(f"meta/state L count {m_l.group(1)} != actual {len(defined_l)}")
        m_lw = re.search(r"其中\s*(\d+)\s*条\s*withdrawn", state_plain)
        if not m_lw:
            warnings.append("meta/status/state.md has no parseable withdrawn-L count")
        elif int(m_lw.group(1)) != len(withdrawn_l):
            errors.append(f"meta/state withdrawn-L count {m_lw.group(1)} != actual {len(withdrawn_l)}")

        objects_text = texts.get(objects_path, "")
        if objects_text:
            obj_ids = re.findall(r"^\|\s*(O-[CFTMNRP]\d\d)\s*\|", objects_text, re.M)
            obj_withdrawn = len(re.findall(r"^\|\s*O-[CFTMNRP]\d\d\s*\|\s*（已撤回）", objects_text, re.M))
            m_reg = re.search(r"\|\s*注册对象\s*\|\s*\*\*(\d+)\*\*", objects_text)
            m_exist = re.search(r"\|\s*现存对象\s*\|\s*\*\*(\d+)\*\*", objects_text)
            m_w = re.search(r"\|\s*已撤回\s*\|\s*(\d+)：", objects_text)
            if not m_reg or int(m_reg.group(1)) != len(obj_ids):
                errors.append(f"10_topics/objects.md header registered count != actual rows ({len(obj_ids)})")
            if not m_exist or int(m_exist.group(1)) != len(obj_ids) - obj_withdrawn:
                errors.append(f"10_topics/objects.md header existing count != actual ({len(obj_ids) - obj_withdrawn})")
            if not m_w or int(m_w.group(1)) != obj_withdrawn:
                errors.append(f"10_topics/objects.md header withdrawn count != actual ({obj_withdrawn})")
            m_full = re.search(r"全表\s*(\d+)\s*行计\s*H3\s*(\d+)\s*/\s*H2\s*(\d+)", objects_text)
            if m_full and (
                int(m_full.group(1)) != len(obj_ids)
                or int(m_full.group(2)) != object_counts.get("H3", 0)
                or int(m_full.group(3)) != object_counts.get("H2", 0)
            ):
                errors.append(
                    "10_topics/objects.md full-table count != actual "
                    f"({len(obj_ids)} rows, H3 {object_counts.get('H3', 0)}, H2 {object_counts.get('H2', 0)})"
                )
            m_type = re.search(r"\|\s*类型（注册）\s*\|\s*([^|]+)\|", objects_text)
            if m_type:
                got = dict(re.findall(r"([CFTMNRP])\s+(\d+)", m_type.group(1)))
                for letter in "CFTMNRP":
                    actual_type = sum(1 for oid in obj_ids if oid[2] == letter)
                    if int(got.get(letter, -1)) != actual_type:
                        errors.append(f"10_topics/objects.md type {letter} count {got.get(letter)} != actual {actual_type}")

        def count_probation(paths_iter):
            n = 0
            for p in paths_iter:
                if os.path.exists(p):
                    fm, _ = parse_frontmatter(open(p, encoding="utf-8").read())
                    if fm and scalar(fm, "admission") == "admitted (probation)":
                        n += 1
            return n

        actual_p_prob = count_probation(os.path.join(papers_dir, d, "card.md") for d in paper_dirs)
        actual_o_prob = count_probation(os.path.join(oss_dir, d, "card.md") for d in oss_projects)
        actual_w_prob = count_probation(
            os.path.join(dp, fn)
            for lane_dir in material_lane_dirs if os.path.isdir(lane_dir)
            for dp, _, fns in os.walk(lane_dir)
            for fn in fns if fn.endswith(".card.md")
        )
        for label, pat, actual in (
            ("paper probation", r"\|\s*论文\s*\|[^\n]*?\+\s*(\d+)\s*admitted \(probation\)", actual_p_prob),
            ("oss probation", r"\|\s*开源\s*\|[^\n]*?\+\s*(\d+)\s*admitted \(probation\)", actual_o_prob),
            ("web probation", r"\|\s*材料卡\s*\|[^\n]*?\+\s*(\d+)\s*admitted \(probation\)", actual_w_prob),
        ):
            m_pr = re.search(pat, state_plain)
            if not m_pr:
                warnings.append(f"meta/status/state.md has no parseable {label} count")
            elif int(m_pr.group(1)) != actual:
                errors.append(f"meta/state {label} count {m_pr.group(1)} != actual {actual}")

        # 01/02 A/B/C/gap agreement with 01-chapters/01-overview.md
        for dcode, dname in (("01", "01-capability-status"), ("02", "02-engineering-playbook")):
            ov_path = os.path.join(ROOT, "20_deliverables", dname, "01-chapters/01-overview.md")
            if os.path.exists(ov_path):
                ov_plain = re.sub(r"[`*]", "", open(ov_path, encoding="utf-8").read())
                m_st = re.search(
                    rf"{re.escape(dname)}（A=(\d+)\s*/\s*B=(\d+)\s*/\s*C=(\d+)[^）]*?gap=(\d+)）",
                    state_plain,
                )
                m_ov = re.search(
                    r"计数[：:]\s*A=(\d+)[^/\n]*/\s*B=(\d+)[^/\n]*/\s*C=(\d+)[^\n]*?gap=(\d+)",
                    ov_plain,
                )
                if not m_st or not m_ov:
                    warnings.append(f"meta/state or {dcode} overview A/B/C/gap count not parseable (prevent silent skip)")
                elif m_st.groups() != m_ov.groups():
                    errors.append(f"meta/state {dcode} counts {m_st.groups()} != overview {m_ov.groups()}")

        # 10 A-class count agreement with 08-cases.md 主台账
        cases_path = os.path.join(ROOT, "20_deliverables/10-production-landscape/01-chapters/08-cases.md")
        if os.path.exists(cases_path):
            cases_txt = open(cases_path, encoding="utf-8").read()
            m_sec = re.search(r"## (?:6|8)\.1 主台账(.*?)(?:\n### |\n## |\Z)", cases_txt, re.S)
            if m_sec:
                a_rows = re.findall(r"^\|\s*\d+\s*\|[^\n]*\|\s*\*\*A(?:（probation）|（弱）)?\*\*\s*\|", m_sec.group(1), re.M)
                m_10 = re.search(r"(\d+)\s*条\s*A\s*类\s*admitted/probation\s*生产证据", state_plain)
                if m_10 and int(m_10.group(1)) != len(a_rows):
                    errors.append(f"meta/state 10 A-class count {m_10.group(1)} != actual {len(a_rows)}")

    # Quality-review score tables must be reproducible; historical 2026-11 reports are exempt
    # after the append-only correction.  New reports (2026-12 onward) are gated.
    if quality_check_file is not None:
        qreview_re = re.compile(r"^meta/records/workpapers/(20\d{2}-\d{2}-\d{2})-quality-review(?:-.+)?\.md$")
        for path in sorted(texts):
            name = rel(path)
            mq = qreview_re.match(name)
            if not mq or mq.group(1) < "2026-12-01":
                continue
            qlines, mismatch = quality_check_file(Path(path))
            if not qlines:
                errors.append(f"quality review missing v1.3 score table: {name}")
            elif mismatch:
                errors.append(f"quality score table not reproducible: {name} (run meta/tools/quality_score.py)")

    # 12b. Guard against re-introducing the withdrawn O-F14 additive-profit framing.
    additivity_re = re.compile(r"吃掉(?:大部分|主要)收益|占总边际增益约\s*73%|薄层吃掉\s*73%|七成大坑")
    for path, text in texts.items():
        if rel(path).startswith("20_deliverables/") and additivity_re.search(text):
            errors.append(f"stale additive-profit wording in {rel(path)}")
    for spath in sorted(glob_mod.glob(os.path.join(ROOT, "20_deliverables", "**", "*.svg"), recursive=True)):
        if additivity_re.search(open(spath, encoding="utf-8").read()):
            errors.append(f"stale additive-profit wording in {rel(spath)}")

    # 13. Patchwork-banner rot, cross-deliverable Wave sync & retired tag residue
    wave2_ids = {"E-37", "E-38", "E-39", "E-40", "E-41"}
    wave2_hits = {"START": 0, "01": 0, "02": 0, "03": 0}
    zombie_re = re.compile(r"\binverse_edge\b|Layer A|Layer B|DESCRIBE\(iri\)|concept_card|entailed\|supported\|related\|unrelated|POLAR 用|T1–T5 类型化逆关系")
    deliv_leak_re = re.compile(r"\bYovole\b|DeepSeek-V4-Flash|qwen3\.8-27b|\bTimebox\b")
    retired_tag_re = re.compile(r"09-appendix|支撑 04|支撑 05|和 04 的区别|R9（设计）")

    for path, text in texts.items():
        name = rel(path)
        if name == "20_deliverables/START.md":
            wave2_hits["START"] += sum(text.count(eid) for eid in wave2_ids)
        elif name.startswith("20_deliverables/01-capability-status/"):
            wave2_hits["01"] += sum(text.count(eid) for eid in wave2_ids)
        elif name.startswith("20_deliverables/02-engineering-playbook/"):
            wave2_hits["02"] += sum(text.count(eid) for eid in wave2_ids)
        elif name.startswith("20_deliverables/03-mechanism-reference/"):
            wave2_hits["03"] += sum(text.count(eid) for eid in wave2_ids)

        # Retired tags & deliverable leak hard guards
        if (name == "10_topics/conclusions.md" or name.startswith("20_deliverables/")) and "/records/workpapers/" not in name and "/03-data/" not in name:
            for lineno, line in enumerate(text.splitlines(), 1):
                m_ret = retired_tag_re.search(line)
                if m_ret and not re.search(r"ADR 0015|原 04 已退役|已改名", line):
                    errors.append(f"retired deliverable tag {m_ret.group(0)!r}: {name}:{lineno}")
                if name.startswith("20_deliverables/"):
                    m_lk = deliv_leak_re.search(line)
                    if m_lk:
                        errors.append(f"internal lab/timebox leak {m_lk.group(0)!r} in deliverable: {name}:{lineno}")
                    local_l = re.findall(r"\b(0[1-6]-L\d+)\b", line)
                    if local_l and not caveat_re.search(line):
                        errors.append(f"topic-local L-id leak {sorted(set(local_l))} in deliverable: {name}:{lineno}")

        # Patchwork-banner rot check on core body chapters
        is_core_chapter = (
            name == "20_deliverables/01-capability-status/01-chapters/04-capabilities.md"
            or (name.startswith("20_deliverables/02-engineering-playbook/02-recipes/") and not name.endswith("README.md"))
            or (name.startswith("20_deliverables/03-mechanism-reference/02-positions/") and not name.endswith("README.md"))
        )
        if is_core_chapter and any(eid in text for eid in ("E-34", "E-37", "E-38", "E-39", "E-40")):
            in_hist = False
            rot_lines = []
            for lineno, line in enumerate(text.splitlines(), 1):
                if re.match(r"^#{2,4}\s+", line):
                    in_hist = bool(re.search(r"历史|撤回|W-0|可抄锚点", line))
                    continue
                if in_hist or caveat_re.search(line):
                    continue
                if zombie_re.search(line):
                    rot_lines.append(lineno)
            if rot_lines:
                warnings.append(
                    f"patchwork-banner rot (withdrawn spec markers in upgraded chapter): {name} lines {rot_lines[:5]}"
                )

    if wave2_hits["01"] > 0 and wave2_hits["02"] > 0:
        for bucket in ("START", "03"):
            if wave2_hits[bucket] == 0:
                warnings.append(f"cross-deliverable Wave-2 drift: {bucket} has 0 hits for E-37..E-41 while 01/02 cite them")

    # 14. Deliverable content hygiene (warn-only: top banner, calendar boxes, prose inline-code density)
    calendar_re = re.compile(r"\bWeek\s*\d+|90\s*天试点|2\s*周内|2\s*周\s*shadow|3[–-]5\s*天|2[–-]4\s*周|两周\s*sprint|\bTimebox\b")
    code_density_re = re.compile(r"\b(?:E-\d{2}|O-[A-Z]\d{2}|Q-\d{2}|C-\d{2}|W-\d{2}|K[0-4]x?|R\d{1,2}|P[1-3][ab]|M[1-5]|X[1-9]|0[1-6]-L\d+)\b")
    exempt_hygiene = {
        "SCOPE.md", "README.md", "AGENTS.md",
        "20_deliverables/01-capability-status/02-reference/01-glossary.md",
        "20_deliverables/01-capability-status/02-reference/02-canonical.md",
        "20_deliverables/02-engineering-playbook/04-appendices/02-traceability.md",
        "20_deliverables/02-engineering-playbook/04-appendices/05-glossary.md",
        "20_deliverables/02-engineering-playbook/04-appendices/06-canonical.md",
        "20_deliverables/03-mechanism-reference/04-evidence/01-ledger.md",
        "20_deliverables/03-mechanism-reference/05-reference/01-glossary.md",
        "20_deliverables/10-production-landscape/01-chapters/11-sources.md",
    }
    density_stats = {k: [0, 0] for k in ("01", "02", "03", "10")}
    main_density_stats = {k: [0, 0] for k in ("01", "02", "03", "10")}
    top_banner_warns = 0
    calendar_warns = 0
    for path, text in texts.items():
        name = rel(path)
        if not name.startswith("20_deliverables/") or "/records/workpapers/" in name or "/03-data/" in name:
            continue
        bname = os.path.basename(name)
        m_grp = re.match(r"^20_deliverables/(\d{2})-", name)
        if m_grp and bname != "SCOPE.md":
            grp = m_grp.group(1)
            if grp in density_stats:
                body_only = re.sub(r"^---.*?---\n", "", text, flags=re.S)
                body_only = strip_code(body_only)
                prose_lines = [l for l in body_only.splitlines() if not l.lstrip().startswith(("|", "#", ">", "<"))]
                prose_clean = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", "\n".join(prose_lines))
                c_len = len(re.sub(r"\s+", "", prose_clean))
                c_hits = len(code_density_re.findall(prose_clean))
                density_stats[grp][0] += c_len
                density_stats[grp][1] += c_hits
                if not any(seg in name for seg in ("/02-reference/", "/05-reference/", "/04-appendices/", "/04-evidence/")) and bname != "README.md":
                    main_density_stats[grp][0] += c_len
                    main_density_stats[grp][1] += c_hits
        if bname in exempt_hygiene or name in exempt_hygiene:
            continue
        lines = text.splitlines()
        h1 = next((i for i, l in enumerate(lines) if l.startswith("# ")), None)
        if h1 is not None:
            h2 = next((i for i, l in enumerate(lines[h1 + 1:], h1 + 1) if re.match(r"^#{2,3}\s", l)), len(lines))
            seg = lines[h1 + 1:h2]
            q_lines = [l for l in seg if l.startswith(">")]
            blocks = 0
            in_b = False
            for l in seg:
                if l.startswith(">"):
                    if not in_b:
                        blocks += 1
                        in_b = True
                else:
                    in_b = False
            if len(q_lines) > 3 or blocks >= 2:
                top_banner_warns += 1
        for lineno, line in enumerate(strip_code(text).splitlines(), 1):
            if calendar_re.search(line):
                calendar_warns += 1
                break
    if top_banner_warns:
        warnings.append(f"content hygiene (top banner >3L or >=2 blocks): {top_banner_warns} deliverable prose pages")
    if calendar_warns:
        warnings.append(f"content hygiene (subjective calendar schedule box): {calendar_warns} deliverable prose pages")
    for grp, (clen, chits) in main_density_stats.items():
        if clen > 0:
            rate = chits * 1000.0 / clen
            if rate > 2.0:
                warnings.append(f"content hygiene (main-chapter prose inline-code density >2.0/1k): {grp}={rate:.2f}/1k")

    # 15. Deliverable directory, file, H1 chapter numbering continuity & legacy path guard (ADR 0017)
    legacy_dir_re = re.compile(r"\b(?:02-sections|03-recipes|03-positions|04-across-positions|04-operations|05-appendices|05-evidence|09-data)/")
    for path, text in texts.items():
        name = rel(path)
        if (
            (
                name in ("AGENTS.md", "README.md")
                or name.startswith(("20_deliverables/", "meta/workflow/", "meta/rules/", "meta/deliverables/"))
            )
            and "/records/workpapers/" not in name
            and "/archive/" not in name
        ):
            for lineno, line in enumerate(text.splitlines(), 1):
                m_leg = legacy_dir_re.search(line)
                if m_leg and not re.search(r"ADR 0017|历史|旧名|曾用|原目录", line):
                    errors.append(f"stale pre-ADR-0017 path {m_leg.group(0)!r}: {name}:{lineno}")

    for dname in ("01-capability-status", "02-engineering-playbook", "03-mechanism-reference", "10-production-landscape"):
        droot = os.path.join(deliv_root, dname)
        if not os.path.isdir(droot):
            continue
        subdirs = sorted(e for e in os.listdir(droot) if os.path.isdir(os.path.join(droot, e)) and not e.startswith("_"))
        sub_nums = []
        for sd in subdirs:
            m = re.match(r"^(\d{2})-", sd)
            if not m:
                errors.append(f"deliverable subdir missing 2-digit prefix: 20_deliverables/{dname}/{sd}")
            else:
                sub_nums.append(int(m.group(1)))
            if sd == "03-data":
                continue
            sd_path = os.path.join(droot, sd)
            md_entries = sorted(e for e in os.listdir(sd_path) if e.endswith(".md") and e != "README.md")
            fnums = []
            for fe in md_entries:
                fm = re.match(r"^(\d{2})-", fe)
                if not fm:
                    errors.append(f"deliverable file missing 2-digit prefix: 20_deliverables/{dname}/{sd}/{fe}")
                else:
                    fnum = int(fm.group(1))
                    fnums.append(fnum)
                    if sd == "01-chapters":
                        fp = os.path.join(sd_path, fe)
                        h1_line = next((l for l in open(fp, encoding="utf-8") if l.startswith("# ")), "")
                        hm = re.match(r"^#\s+(\d+)\.\s+", h1_line)
                        if not hm or int(hm.group(1)) != fnum:
                            errors.append(
                                f"chapter H1 number mismatch in 20_deliverables/{dname}/{sd}/{fe}: expected '# {fnum}. ...', got {h1_line.strip()!r}"
                            )
            if fnums and fnums != list(range(1, len(fnums) + 1)):
                errors.append(f"non-contiguous file numbering in 20_deliverables/{dname}/{sd}: {fnums}")
        if sub_nums and sub_nums != list(range(1, len(sub_nums) + 1)):
            errors.append(f"non-contiguous subdir numbering in 20_deliverables/{dname}: {sub_nums}")

    # 16. Pure JSON spec validity in 02-engineering-playbook & Cross-deliverable W-table consistency
    json_fence_re = re.compile(r"```json\s*\n(.*?)```", re.S)
    for path, text in texts.items():
        name = rel(path)
        if not name.startswith("20_deliverables/02-engineering-playbook/"):
            continue
        for idx, m_js in enumerate(json_fence_re.finditer(text), 1):
            try:
                json.loads(m_js.group(1))
            except json.JSONDecodeError as exc:
                lineno = text[:m_js.start()].count("\n") + 1
                errors.append(f"invalid ```json block #{idx} in {name}:{lineno}: {exc.msg}")

    w_expected = {
        "W-01": r"E-02|Ontology Catch",
        "W-02": r"E-03|OA-RAG",
        "W-03": r"E-04|E-13|POLAR",
        "W-04": r"E-16|OntoAct",
        "W-05": r"Grid|电力|电网|R12",
        "W-06": r"Commit Boundary|提交边界|2610\.37407",
    }
    for w_rel in (
        "20_deliverables/01-capability-status/02-reference/02-canonical.md",
        "20_deliverables/02-engineering-playbook/04-appendices/06-canonical.md",
        "20_deliverables/03-mechanism-reference/04-evidence/01-ledger.md",
    ):
        w_abs = os.path.join(ROOT, w_rel)
        if w_abs not in texts:
            continue
        w_rows = {}
        for line in texts[w_abs].splitlines():
            mw = re.match(r"^\|\s*(?:\*\*)?(W-0[1-6])(?:\*\*)?\s*\|(.+)", line)
            if mw:
                w_rows[mw.group(1)] = mw.group(2)
        for wid, pat in w_expected.items():
            if wid not in w_rows:
                errors.append(f"missing {wid} row in W-table: {w_rel}")
            elif not re.search(pat, w_rows[wid]):
                errors.append(f"W-table drift on {wid} in {w_rel}: expected /{pat}/, got {w_rows[wid][:60]!r}")

    # 17. Upstream source quality & anti-noise hygiene (ADR 0005 read-only, warn-only)
    conceptual_prob_re = re.compile(r"无实证基准|0\s*实验|Conceptual Only|纯概念推演")
    for d in paper_dirs:
        pcard = os.path.join(papers_dir, d, "card.md")
        pdig = os.path.join(papers_dir, d, "digest.md")
        if pcard in texts:
            cfm, cbody = parse_frontmatter(texts[pcard])
            if cfm and scalar(cfm, "admission") == "admitted (probation)" and conceptual_prob_re.search(texts[pcard]):
                warnings.append(f"probation paper declares conceptual/zero-eval (violates CHARTER §4.4.3): 00_src/papers/{d}/card.md")
        if pdig in texts:
            dfm, dbody = parse_frontmatter(texts[pdig])
            if not dfm or not scalar(dfm, "enabler"):
                warnings.append(f"paper digest missing enabler frontmatter: 00_src/papers/{d}/digest.md")
            if "## 8." not in dbody:
                warnings.append(f"paper digest missing required anchor '## 8.': 00_src/papers/{d}/digest.md")

    # 18. 1+3 Instruction-layer gatekeeper hygiene (ADR 0012 + E-42 anti-bloat / anti-drift)
    required_agents = (
        ("AGENTS.md", 90),
        ("00_src/AGENTS.md", 80),
        ("10_topics/AGENTS.md", 80),
        ("20_deliverables/AGENTS.md", 80),
    )
    mutable_agents_count_re = re.compile(
        r"(?:\b\d+\s*(?:篇论文|个开源|张材料卡|份在库材料|个\s*md)\b|\bE-01[–-]E-\d+\b|\bA=\d+\s*/\s*B=\d+|\b(?:E|L)=\d{2,}\b)"
    )
    for ag_rel, max_lines in required_agents:
        ag_abs = os.path.join(ROOT, ag_rel)
        if ag_abs not in texts:
            errors.append(f"missing required instruction gatekeeper: {ag_rel}")
            continue
        ag_lines = texts[ag_abs].splitlines()
        if len(ag_lines) > max_lines:
            errors.append(f"instruction gatekeeper bloat ({len(ag_lines)} > {max_lines} lines): {ag_rel}")
        for lineno, line in enumerate(ag_lines, 1):
            m_mc = mutable_agents_count_re.search(line)
            if m_mc:
                errors.append(
                    f"hardcoded mutable count {m_mc.group(0)!r} in instruction gatekeeper {ag_rel}:{lineno} (point to state.md instead)"
                )

    # 19. Numbered pipeline directories (ADR 0019)
    for old, new in (("src", "00_src"), ("topics", "10_topics"), ("deliverables", "20_deliverables")):
        if not os.path.isdir(os.path.join(ROOT, new)):
            errors.append(f"missing numbered pipeline directory: {new}/")
        if os.path.isdir(os.path.join(ROOT, old)):
            errors.append(f"legacy pipeline directory present: {old}/ (renamed to {new}/ per ADR 0019)")
    legacy_pipeline_ref = re.compile(r"(?<![\w./-])((?:\.\./|\./)*)(src|topics|deliverables)/")
    for ag_rel in (
        "README.md",
        "AGENTS.md",
        "00_src/README.md",
        "00_src/AGENTS.md",
        "10_topics/README.md",
        "10_topics/AGENTS.md",
        "20_deliverables/README.md",
        "20_deliverables/AGENTS.md",
    ):
        for lineno, line in enumerate(texts.get(os.path.join(ROOT, ag_rel), "").splitlines(), 1):
            m_old = legacy_pipeline_ref.search(strip_code(line))
            if m_old:
                errors.append(
                    f"stale pre-ADR-0019 pipeline path {m_old.group(0)!r} in {ag_rel}:{lineno} (use 00_src/10_topics/20_deliverables)"
                )

    # 20. Governance structure, RE line registry & hot zone (2026-12-17 framework migration)
    for legacy in ("adr", "meta/audits", "20_deliverables/_workpapers"):
        if os.path.exists(os.path.join(ROOT, legacy)):
            errors.append(f"legacy structure still present: {legacy}/ (see meta/records and meta/adr)")
    for required in (
        "meta/adr/README.md",
        "meta/status/current.md",
        "meta/status/registry.md",
        "meta/status/open-items.md",
        "meta/records/decisions.md",
        "meta/records/README.md",
        "meta/rules/process.md",
        "meta/rules/gates.md",
    ):
        if not os.path.exists(os.path.join(ROOT, required)):
            errors.append(f"missing required governance file: {required}")
    topics_root = os.path.join(ROOT, "10_topics")
    registry_text = texts.get(os.path.join(ROOT, "meta/status/registry.md"), "")
    for line_dir in sorted(glob_mod.glob(os.path.join(topics_root, "re-0[1-6]-*"))):
        line_name = os.path.basename(line_dir)
        m_line = re.match(r"re-(0[1-6])-", line_name)
        if not m_line:
            errors.append(f"bad RE directory name: 10_topics/{line_name}")
            continue
        want = f"RE-{m_line.group(1)}"
        line_readme = os.path.join(line_dir, "README.md")
        if not os.path.exists(line_readme):
            errors.append(f"missing line README: 10_topics/{line_name}/README.md")
            continue
        fm, _ = parse_frontmatter(open(line_readme, encoding="utf-8").read())
        if not fm or scalar(fm, "line") != want:
            errors.append(f"line frontmatter missing/mismatched: 10_topics/{line_name}/README.md (want line: {want})")
        if not re.search(rf"\b{re.escape(want)}\b", registry_text):
            errors.append(f"RE registry missing {want} (10_topics/{line_name})")
    for legacy_line in sorted(d for d in os.listdir(topics_root) if re.match(r"^0[1-6]-", d)):
        errors.append(f"legacy RE line directory: 10_topics/{legacy_line} (use re-0N-<slug>)")
    current_path = os.path.join(ROOT, "meta/status/current.md")
    if current_path in texts:
        cur_text = texts[current_path]
        m_goal = re.search(r"^## 当前目标[^\n]*\n(.*?)(?=^## |\Z)", cur_text, re.M | re.S)
        if not m_goal:
            errors.append("meta/status/current.md missing '## 当前目标' section")
        else:
            goal_rows = [ln for ln in m_goal.group(1).splitlines() if ln.startswith("| **")]
            if len(goal_rows) > 3:
                errors.append(f"meta/status/current.md has {len(goal_rows)} goals; hot zone allows at most 3")

    # 21. Progressive-disclosure entry contracts (process §10, loading.md)
    for spath in sorted(glob_mod.glob(os.path.join(ROOT, "10_topics", "re-0[1-6]-*", "*", "README.md"))):
        sub = os.path.basename(os.path.dirname(spath))
        if sub.startswith("_") or sub == "runs":
            continue
        stext = texts.get(spath)
        if stext is None:
            continue
        line_count = len(stext.splitlines())
        if line_count > 80:
            errors.append(
                f"subtopic README exceeds 80 lines ({line_count}): {rel(spath)} "
                "(process §10: keep dashboard one screen; move detail to mechanism/findings)"
            )
    for ddir in sorted(glob_mod.glob(os.path.join(ROOT, "20_deliverables", "[0-9][0-9]-*"))):
        if not os.path.isdir(ddir):
            continue
        readme = os.path.join(ddir, "README.md")
        if readme in texts and not re.search(r"^##\s+阅读顺序\s*$", texts[readme], re.M):
            errors.append(f"deliverable README missing '## 阅读顺序': {rel(readme)}")
        guide = os.path.join(ddir, "01-chapters", "02-guide.md")
        if guide in texts and "不要先读" not in texts[guide] and "不读" not in texts[guide]:
            errors.append(f"deliverable guide missing '不要先读/不读' list: {rel(guide)}")
    loading_path = os.path.join(ROOT, "meta/workflow/loading.md")
    if loading_path in texts:
        for lineno, line in enumerate(texts[loading_path].splitlines(), 1):
            if re.search(r"\]\([^)]*archive/[^)]*\)", line):
                errors.append(
                    f"loading.md links archived material as a loading path: line {lineno} "
                    "(keep the loading path current; historical provenance belongs in records)"
                )

    # 8. summary
    print(f"md files: {len(files)}  papers: {len(paper_dirs)}  open-source: {len(oss_projects)}")
    print(f"defined: E={len(defined_e)} Q={len(defined_q)} C={len(defined_c)} L={len(defined_l)}")
    print(f"conclusion levels: {dict(counts)}")
    print(f"evidence_role: {dict(role_counts)}")
    if object_ids:
        print(f"objects: {len(object_ids)} (H3 {object_counts.get('H3', 0)} / H2 {object_counts.get('H2', 0)} / H1 {object_counts.get('H1', 0)})")
    print(f"execution_form: {dict(form_counts)}")
    main_density_str = "  ".join(
        f"{k}={((v[1] / (v[0] / 1000)) if v[0] else 0):.2f}/1k"
        for k, v in main_density_stats.items()
    )
    density_str = "  ".join(
        f"{k}={((v[1] / (v[0] / 1000)) if v[0] else 0):.2f}/1k"
        for k, v in density_stats.items()
    )
    print(f"prose inline-code density (main chapters): {main_density_str}")
    print(f"prose inline-code density (all files):     {density_str}")
    if warnings:
        print(f"\nWARNINGS ({len(warnings)})")
        for w in warnings:
            print("  -", w)
    if errors:
        print(f"\nERRORS ({len(errors)})")
        for e in errors:
            print("  -", e)
        return 1
    if warnings:
        print("\nFAIL: warnings present; 0 warnings required")
        return 1
    print("\nOK: links, anchors, frontmatter, ids, inventory, counts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
