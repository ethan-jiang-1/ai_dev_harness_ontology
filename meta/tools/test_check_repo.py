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

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp.cleanup()

    def _original(self, rel: str) -> str:
        if rel not in self._clean:
            self._clean[rel] = (REPO / rel).read_text(encoding="utf-8")
        return self._clean[rel]

    def _mutate(self, rel: str, old: str, new: str) -> None:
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
            if p.read_text(encoding="utf-8") != text:
                _atomic_write(p, text)
        self._clean.clear()

    def test_re04_thin_page_not_self_marked(self) -> None:
        rel = "10_topics/re-04-state/identity/README.md"
        self._mutate(rel, "**薄页（<2 篇独立来源）**", "**本页**")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("thin page not self-marked", proc.stdout + proc.stderr)
        self.assertIn("re-04-state/identity", proc.stdout + proc.stderr)

    def test_main_chapter_density_threshold(self) -> None:
        rel = "20_deliverables/01-capability-status/01-chapters/01-overview.md"
        p = self.copy / rel
        text = p.read_text(encoding="utf-8")
        _atomic_write(p, text + ("\n\n" + " ".join(["`E-01`"] * 400) + "\n"))
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("main-chapter prose inline-code density", proc.stdout + proc.stderr)
        self.assertIn(">2.0/1k", proc.stdout + proc.stderr)

    def test_withdrawn_id_needs_caveat_in_each_sentence_segment(self) -> None:
        rel = "20_deliverables/START.md"
        p = self.copy / rel
        text = p.read_text(encoding="utf-8")
        _atomic_write(p, text + "\n\n测试种子：旧结论 E-15。该旧结论已撤回，仅作历史。\n")
        proc = self._run()
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("uncaveated withdrawn ['E-15']", proc.stdout + proc.stderr)

    def test_state_md_count_mismatch(self) -> None:
        rel = "meta/status/state.md"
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


if __name__ == "__main__":
    unittest.main(verbosity=2)
