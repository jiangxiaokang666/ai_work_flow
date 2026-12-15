#!/usr/bin/env python3
# 汇总运行 .agents 下所有测试目录：目录名带连字符（如 skills/feature-dev）时 unittest discover 不会自动递归，
# 所以逐个 tests 目录单独 discover 再合并。
#   python .agents/scripts/run_tests.py [-v]
from __future__ import annotations

from pathlib import Path
import sys
import unittest


AGENTS_ROOT = Path(__file__).resolve().parents[1]


def test_dirs() -> list[Path]:
    return sorted(path for path in AGENTS_ROOT.rglob("tests") if path.is_dir() and any(path.glob("test_*.py")))


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    verbosity = 2 if "-v" in argv else 1
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    directories = test_dirs()
    if not directories:
        print("没有找到测试目录。", file=sys.stderr)
        return 2
    for directory in directories:
        suite.addTests(loader.discover(str(directory), pattern="test_*.py", top_level_dir=str(directory)))
    result = unittest.TextTestRunner(verbosity=verbosity).run(suite)
    print(f"测试目录：{', '.join(str(path.relative_to(AGENTS_ROOT)) for path in directories)}")
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
