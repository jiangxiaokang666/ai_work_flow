# Tests for verify_doc_budgets.py：常驻文档字数预算门禁。计数口径为非空白字符数。
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "verify_doc_budgets.py"


def run_budget(cwd: Path, *args: str) -> tuple[int, str, str]:
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=cwd,
        capture_output=True,
        env=env,
    )
    return (
        result.returncode,
        result.stdout.decode("utf-8", errors="replace"),
        result.stderr.decode("utf-8", errors="replace"),
    )


class BudgetTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._temp = tempfile.TemporaryDirectory()
        self.addCleanup(self._temp.cleanup)
        self.dir = Path(self._temp.name)

    def write_manifest(self, payload: object) -> Path:
        path = self.dir / "manifest.json"
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        return path

    def run_with(self, payload: object, *args: str) -> tuple[int, str, str]:
        return run_budget(
            self.dir,
            "--manifest", str(self.write_manifest(payload)),
            "--root", str(self.dir),
            *args,
        )


class CountingTests(BudgetTestCase):
    def test_counts_non_whitespace_characters(self) -> None:
        path = self.dir / "entry.md"
        path.write_text("中 文\n\nabc  de\n", encoding="utf-8")

        code, out, _ = self.run_with({"entry.md": 9}, "--list")

        self.assertEqual(code, 0)
        self.assertIn("9", out)

    def test_exact_ceiling_passes(self) -> None:
        path = self.dir / "entry.md"
        path.write_text("一二三", encoding="utf-8")

        code, _, err = self.run_with({"entry.md": 3})

        self.assertEqual(code, 0, err)
        self.assertIn("都在上限内", self.run_with({"entry.md": 3})[1])

    def test_one_over_fails(self) -> None:
        path = self.dir / "entry.md"
        path.write_text("一二三四", encoding="utf-8")

        code, out, err = self.run_with({"entry.md": 3})

        self.assertEqual(code, 1, out)
        self.assertIn("OVER", out)
        self.assertIn("4 字超过 3 字上限", err)


class FailureTests(BudgetTestCase):
    def test_missing_file_fails(self) -> None:
        code, out, err = self.run_with({"nope.md": 100})

        self.assertEqual(code, 1, out)
        self.assertIn("MISS", out)
        self.assertIn("不存在", err)

    def test_zero_ceiling_fails(self) -> None:
        (self.dir / "entry.md").write_text("x", encoding="utf-8")

        code, out, err = self.run_with({"entry.md": 0})

        self.assertEqual(code, 2)
        self.assertIn("BAD", out)
        self.assertIn("正整数", err)

    def test_negative_ceiling_fails(self) -> None:
        code, _, err = self.run_with({"entry.md": -5})

        self.assertEqual(code, 2)
        self.assertIn("正整数", err)

    def test_non_integer_ceiling_fails(self) -> None:
        code, _, err = self.run_with({"entry.md": "100"})

        self.assertEqual(code, 2)
        self.assertIn("正整数", err)

    def test_boolean_ceiling_fails(self) -> None:
        code, _, err = self.run_with({"entry.md": True})

        self.assertEqual(code, 2)
        self.assertIn("正整数", err)

    def test_absolute_path_fails(self) -> None:
        code, _, err = self.run_with({"C:/tmp/entry.md": 10})

        self.assertEqual(code, 2)
        self.assertIn("相对路径", err)

    def test_invalid_json_fails(self) -> None:
        path = self.dir / "manifest.json"
        path.write_text("{ not json", encoding="utf-8")

        code, _, err = run_budget(self.dir, "--manifest", str(path))

        self.assertEqual(code, 2)
        self.assertIn("JSON", err)

    def test_top_level_not_object_fails(self) -> None:
        code, _, err = self.run_with([1, 2, 3])

        self.assertEqual(code, 2)
        self.assertIn("顶层必须是对象", err)

    def test_manifest_missing_fails(self) -> None:
        code, _, err = run_budget(self.dir, "--manifest", str(self.dir / "none.json"))

        self.assertEqual(code, 2)
        self.assertIn("无法读取", err)


class ListModeTests(BudgetTestCase):
    def test_list_does_not_fail_when_over(self) -> None:
        (self.dir / "entry.md").write_text("一二三四五", encoding="utf-8")

        code, out, _ = self.run_with({"entry.md": 2}, "--list")

        self.assertEqual(code, 0)
        self.assertIn("OVER", out)

    def test_empty_manifest_passes(self) -> None:
        code, out, err = self.run_with({})

        self.assertEqual(code, 0, err)
        self.assertIn("0 个常驻文档", out)


class RepositoryManifestTests(unittest.TestCase):
    def test_repository_entry_is_within_budget(self) -> None:
        code, out, err = run_budget(ROOT)

        self.assertEqual(code, 0, out + err)
        self.assertIn("ENTRY.md", out)
        self.assertIn("ok", out)


if __name__ == "__main__":
    unittest.main()
