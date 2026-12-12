"""اختبار حل الحلقة 1.

بيتأكد إن solution.py بيطبع سطر واحد مش فاضي، وإنه مش سايب النقط زي ما هي.
بيشتغل بـ unittest (جوه بايثون نفسها) وبـ pytest لو كان متسطّب.

    python -m unittest test_solution -v
"""

import os
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOLUTION = HERE / "solution.py"

# أي حد في دول معناه إن صاحب الحل لسه ما كتبش اسمه
PLACEHOLDERS = {"", "...", "..", "اسمك", "اسمك هنا", "name", "your name"}


def run_solution():
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    return subprocess.run(
        [sys.executable, str(SOLUTION)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        timeout=30,
    )


class TestSolution(unittest.TestCase):
    def test_solution_file_exists(self):
        self.assertTrue(SOLUTION.is_file(), "مفيش ملف solution.py جنب الاختبار")

    def test_runs_without_error(self):
        done = run_solution()
        self.assertEqual(done.returncode, 0, "الملف رفض يشتغل:\n" + done.stderr)

    def test_prints_exactly_one_line(self):
        lines = [l for l in run_solution().stdout.splitlines() if l.strip()]
        self.assertEqual(len(lines), 1,
                         "المطلوب سطر واحد بس، وطلع %d سطر" % len(lines))

    def test_line_is_not_empty(self):
        lines = [l for l in run_solution().stdout.splitlines() if l.strip()]
        self.assertTrue(lines and lines[0].strip(),
                        "الملف بيطبع سطر فاضي")

    def test_line_is_not_a_placeholder(self):
        line = run_solution().stdout.strip()
        self.assertNotIn(line.lower(), PLACEHOLDERS,
                         "لسه سايب النقط زي ما هي — اكتب اسمك")


if __name__ == "__main__":
    unittest.main(verbosity=2)
