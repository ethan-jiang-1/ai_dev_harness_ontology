#!/usr/bin/env python3
"""Seeded-fault regression tests for check_repo.py.

Run from anywhere:

    python3 meta/tools/test_check_repo.py

Each test creates one hardlinked copy of the repository (excluding .git), injects
a single deliberate defect by atomic replacement, runs the checker in that copy,
and asserts the expected failure message.  The working tree is never modified.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


def _link_or_copy(src: str, dst: str) -> None:
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def _atomic_write(path: Path, text: str) -> None:
    tmp = path.with_name(path.name + ".seedtest")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


class SeededFaultTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory(prefix="check-repo-seed-")
        cls.copy = Path(cls._tmp.name) / "repo"
        shutil.copytree(
            REPO,
            cls.copy,
            copy_function=_link_or_copy,
            ignore=shutil.ignore_patterns(".git", "__pycache__", ".DS_Store"),
        )
        cls._clean = {}
        cls._created = []

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp.cleanup()

    def _original(self, rel: str) -> str:
        if rel not in self._clean:
            self._clean[rel] = (REPO / rel).read_text(encoding="utf-8")
        return self._clean[rel]

    def _mutate(self, rel: str, old: str, new: str) -> None:
        self._original(rel)
        p = self.copy / rel
        text = p.read_text(encoding="utf-8")
        self.assertIn(old, text, f"fixture text missing in {rel}")
        _atomic_write(p, text.replace(old, new, 1))

    def _run(self):
        proc = subprocess.run(
            [sys.executable, str(self.copy / "meta/tools/check_repo.py")],
            cwd=self.copy,
            capture_output=True,
            text=True,
        )
        return proc

    def tearDown(self) -> None:
        # Restore every file seeded by a test before the next test runs.
        for rel, text in self._clean.items():
            p = self.copy / rel
            if p.exists() and p.read_text(encoding="utf-8") != text:
                _atomic_write(p, text)
        for p in self._created:
            if p.exists():
                p.unlink()
        self._created.clear()
        self._clean.clear()

    def _bump_state_md_count(self, delta: int) -> None:
        rel = "meta/status/state.md"
        self._original(rel)
        p = self.copy / rel
        text = p.read_text(encoding="utf-8")
        m = re.search(r"（(\d+) 个 md；", text)
        self.assertIsNotNone(m)
        n = int(m.group(1)) + delta
        _atomic_write(p, text[:m.start(1)] + str(n) + text[m.end(1):])

    def _add_md(self, rel: str, text: str) -> None:
        p = self.copy / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        self._created.append(p)
        self._bump_state_md_count(1)

    def test_re04_thin_page_not_self_marked(self) -> None:
        rel = "10_topics/re-04-state/identity/README.md"
        self._mutate(rel, "**薄页（<2 篇独立来源）**", "**本页**")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("thin page not self-marked", proc.stdout + proc.stderr)
        self.assertIn("re-04-state/identity", proc.stdout + proc.stderr)

    def test_main_chapter_density_threshold(self) -> None:
        rel = "20_deliverables/01-capability-status/01-chapters/01-overview.md"
        self._original(rel)
        p = self.copy / rel
        text = p.read_text(encoding="utf-8")
        _atomic_write(p, text + ("\n\n" + " ".join(["`E-01`"] * 400) + "\n"))
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("main-chapter prose inline-code density", proc.stdout + proc.stderr)
        self.assertIn(">2.0/1k", proc.stdout + proc.stderr)

    def test_withdrawn_id_needs_caveat_in_each_sentence_segment(self) -> None:
        rel = "20_deliverables/START.md"
        self._original(rel)
        p = self.copy / rel
        text = p.read_text(encoding="utf-8")
        _atomic_write(p, text + "\n\n测试种子：旧结论 E-15。该旧结论已撤回，仅作历史。\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("uncaveated withdrawn ['E-15']", proc.stdout + proc.stderr)

    def test_state_md_count_mismatch(self) -> None:
        rel = "meta/status/state.md"
        self._original(rel)
        p = self.copy / rel
        text = p.read_text(encoding="utf-8")
        m = re.search(r"（(\d+) 个 md；", text)
        self.assertIsNotNone(m, "md count sentence missing")
        n = int(m.group(1))
        _atomic_write(p, text[:m.start(1)] + str(n + 1) + text[m.end(1):])
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("meta/state md count", proc.stdout + proc.stderr)

    def test_probation_card_requires_first_admitted(self) -> None:
        rel = "00_src/papers/2610.11768-narrow-and-deep/card.md"
        self._mutate(rel, "first_admitted: 2026-11-11\n", "")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("probation card missing first_admitted", proc.stdout + proc.stderr)

    def test_withdrawn_claim_ascii_sentence_needs_caveat(self) -> None:
        rel = "10_topics/re-06-measure/claims.md"
        p = self.copy / rel
        self._original(rel)
        _atomic_write(p, p.read_text(encoding="utf-8") + "\n测试：背景见 E-15. 此条已撤回。\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("uncaveated withdrawn ['E-15']", proc.stdout + proc.stderr)

    def test_quality_review_requires_v13_table(self) -> None:
        rel = "meta/records/workpapers/2026-12-17-quality-review-seed.md"
        self._add_md(rel, "# seed quality review\n\nNo score table here.\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("quality review missing v1.3 score table", proc.stdout + proc.stderr)

    def test_quality_review_mismatch_is_error(self) -> None:
        rel = "meta/records/workpapers/2026-12-17-quality-review-mismatch.md"
        rows = [
            ("A1", 11), ("A2", 10), ("A3", 9), ("B1", 9), ("B2", 8), ("B3", 8),
            ("C1", 7), ("C2", 7), ("C3", 6), ("D1", 10), ("D2", 8), ("D3", 7),
        ]
        table = ["| 维度 | 权重 | 01 |", "|---|---:|---:|"]
        table += [f"| {name} | {w} | 4 |" for name, w in rows]
        table.append("| 总分 | 100 | 99.0 |")
        self._add_md(rel, "# seed\n\n### 测试\n" + "\n".join(table) + "\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("quality score table not reproducible", proc.stdout + proc.stderr)

    def test_subtopic_readme_line_budget(self) -> None:
        rel = "10_topics/re-01-constraint/zz-progressive-seed/README.md"
        body = "# seed\n\n" + "\n".join(f"line {i}" for i in range(79)) + "\n"
        self._add_md(rel, body)
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("subtopic README exceeds 80 lines", proc.stdout + proc.stderr)

    def test_deliverable_readme_requires_reading_order(self) -> None:
        rel = "20_deliverables/01-capability-status/README.md"
        self._mutate(rel, "## 阅读顺序", "## 阅读顺序（seed）")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("deliverable README missing '## 阅读顺序'", proc.stdout + proc.stderr)

    def test_loading_md_does_not_default_to_archive(self) -> None:
        rel = "meta/workflow/loading.md"
        p = self.copy / rel
        self._original(rel)
        _atomic_write(p, p.read_text(encoding="utf-8") + "\n\n见 [归档计划](../archive/2026-11/plans/01-capability-status.md)。\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("loading.md links archived material as a loading path", proc.stdout + proc.stderr)

    def test_manifest_source_type_must_match_schema_and_card(self) -> None:
        rel = "00_src/manifest.md"
        self._mutate(rel, "| `standards` | Google OKF v0.1 / v0.2 | 2026-06 / 07 | `blog` |", "| `standards` | Google OKF v0.1 / v0.2 | 2026-06 / 07 | `spec` |")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("invalid source_type 'spec'", proc.stdout + proc.stderr)

    def test_digest_must_not_duplicate_admission(self) -> None:
        rel = "00_src/papers/2610.00037-guarded-commits/digest.md"
        self._mutate(rel, "updated: 2026-11-14\n", "updated: 2026-11-14\nadmission: admitted (probation)\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("digest duplicates card admission field(s)", proc.stdout + proc.stderr)

    def test_probation_expiry_detection(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(self.copy / "meta/tools/check_repo.py"), "--today", "2027-05-12"],
            cwd=self.copy,
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("probation expired on 2027-05-11", proc.stdout + proc.stderr)
        self.assertIn("probation expiring soon on 2027-05-14", proc.stdout + proc.stderr)

    def test_conclusions_blockquote_guards_withdrawn_id(self) -> None:
        rel = "10_topics/conclusions.md"
        self._original(rel)
        p = self.copy / rel
        _atomic_write(p, p.read_text(encoding="utf-8") + "\n> E-06 的论文发现是「已核」。\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("uncaveated withdrawn ['E-06'] in 10_topics/conclusions.md", proc.stdout + proc.stderr)

    def test_quality_score_import_error_fails_loudly(self) -> None:
        rel = "meta/tools/quality_score.py"
        self._original(rel)
        _atomic_write(self.copy / rel, "raise RuntimeError('seed broken helper')\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("quality_score helper unavailable", proc.stdout + proc.stderr)

    def test_broken_relative_link_error(self) -> None:
        rel = "20_deliverables/START.md"
        self._original(rel)
        p = self.copy / rel
        _atomic_write(p, p.read_text(encoding="utf-8") + "\n[seed](./does-not-exist-seed.md)\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("broken link: 20_deliverables/START.md -> ./does-not-exist-seed.md", proc.stdout + proc.stderr)

    def test_bad_frontmatter_enum_error(self) -> None:
        rel = "00_src/standards/google-okf/google-okf.card.md"
        self._mutate(rel, "source_type: blog\n", "source_type: invalid_enum_seed\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("bad source_type 'invalid_enum_seed'", proc.stdout + proc.stderr)

    def test_undefined_e_id_error(self) -> None:
        rel = "20_deliverables/START.md"
        self._original(rel)
        p = self.copy / rel
        _atomic_write(p, p.read_text(encoding="utf-8") + "\nSeed ref E-99.\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("undefined E-99: 20_deliverables/START.md", proc.stdout + proc.stderr)

    def test_oss_missing_commit_pin_error(self) -> None:
        rel = "00_src/open-source/oxigraph-oxigraph/card.md"
        self._original(rel)
        p = self.copy / rel
        txt = re.sub(r"^commit:.*\n", "", p.read_text(encoding="utf-8"), count=1, flags=re.M)
        _atomic_write(p, txt)
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("no commit pin: 00_src/open-source/oxigraph-oxigraph/card.md", proc.stdout + proc.stderr)

    def test_invalid_json_block_error(self) -> None:
        rel = "20_deliverables/02-engineering-playbook/01-chapters/04-approach.md"
        self._original(rel)
        p = self.copy / rel
        _atomic_write(p, p.read_text(encoding="utf-8") + "\n```json\n{bad json}\n```\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("invalid ```json block", proc.stdout + proc.stderr)

    def test_agents_line_bloat_error(self) -> None:
        rel = "20_deliverables/AGENTS.md"
        self._original(rel)
        p = self.copy / rel
        _atomic_write(p, p.read_text(encoding="utf-8") + "\n" + "\n".join(f"seed {i}" for i in range(60)) + "\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("instruction gatekeeper bloat", proc.stdout + proc.stderr)

    def test_papers_manifest_admission_mismatch_error(self) -> None:
        rel = "00_src/papers/manifest.md"
        self._mutate(rel, "| 2 | admitted | 2609.10430 |", "| 2 | admitted (probation) | 2609.10430 |")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("papers/manifest.md admission 'admitted (probation)' != card admission 'admitted'", proc.stdout + proc.stderr)

    def test_standard_missing_gate_error(self) -> None:
        rel = "00_src/standards/w3c-shacl/w3c-shacl.card.md"
        self._mutate(rel, "gate: standard-in-force\n", "")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("standard card missing gate: standard-in-force", proc.stdout + proc.stderr)

    def test_invalid_svg_xml_error(self) -> None:
        rel = "20_deliverables/_figures/three-layers.svg"
        self._original(rel)
        _atomic_write(self.copy / rel, "<svg><unclosed></svg>\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("invalid svg xml", proc.stdout + proc.stderr)

    def test_audit_sources_blast_mode(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(self.copy / "meta/tools/audit_sources.py"), "--source", "2610.11768"],
            cwd=self.copy,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("Blast Radius: `papers/2610.11768-narrow-and-deep`", proc.stdout)
        self.assertIn("`20_deliverables/` files impacted:", proc.stdout)

    def test_audit_sources_dedup_and_liveness_cutoff(self) -> None:
        sys.path.insert(0, str(REPO / "meta/tools"))
        import audit_sources
        blast = audit_sources.deliv_blast(
            {"E-12", "E-36"},
            {
                "E-12": {"01": {"a.md", "b.md"}},
                "E-36": {"01": {"b.md", "c.md"}},
            },
        )
        self.assertEqual(blast, "01:3f")
        self.assertFalse(audit_sources.has_recent_liveness_date("2025-12 release"))
        self.assertFalse(audit_sources.has_recent_liveness_date("standard-in-force"))
        self.assertTrue(audit_sources.has_recent_liveness_date("v0.2 2026-07-24"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
