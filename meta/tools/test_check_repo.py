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


if __name__ == "__main__":
    unittest.main(verbosity=2)
