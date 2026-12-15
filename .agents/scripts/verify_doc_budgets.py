#!/usr/bin/env python3
# 常驻文档的字数预算门禁：按清单逐个校验，超过上限或文件缺失即失败。
#   python .agents/scripts/verify_doc_budgets.py [--list]
"""天花板只降不升，抬上限要先改清单并写明理由。
计数口径是「非空白字符数」，中文按字计，英文按字符计。"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

AGENTS_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = Path(__file__).resolve().parent / "doc-budgets.manifest.json"


def count_text(text: str) -> int:
    return len("".join(text.split()))


def read_manifest(path: Path) -> dict[str, int]:
    try:
        raw = path.read_bytes().decode("utf-8-sig")
    except OSError as error:
        raise ValueError(f"无法读取预算清单：{path} ({error})") from error
    except UnicodeDecodeError as error:
        raise ValueError(f"预算清单必须是 UTF-8：{path}") from error
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValueError(f"预算清单不是合法 JSON：{path} ({error})") from error
    if not isinstance(data, dict):
        raise ValueError(f"预算清单顶层必须是对象（路径 -> 上限）：{path}")
    return data


def check(root: Path, manifest: dict[str, int]) -> tuple[list[str], list[str], list[str]]:
    """返回（每行的状态文本, 清单本身的问题, 内容超限或缺失的问题）。"""
    rows: list[str] = []
    manifest_errors: list[str] = []
    failures: list[str] = []
    for relative, ceiling in manifest.items():
        if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
            manifest_errors.append(f"{relative}: 清单键必须是非空的仓库内相对路径")
            rows.append(f"BAD    {str(relative)}")
            continue
        if not isinstance(ceiling, int) or isinstance(ceiling, bool) or ceiling <= 0:
            manifest_errors.append(f"{relative}: 上限必须是正整数，实际是 {ceiling!r}")
            rows.append(f"BAD    {relative}")
            continue
        target = root / relative
        if not target.is_file():
            failures.append(f"{relative}: 清单里的文件不存在（改名或删除了？同一改动里更新清单）")
            rows.append(f"MISS   {'-':>6} / {ceiling:<6} {relative}")
            continue
        try:
            text = target.read_bytes().decode("utf-8-sig")
        except (OSError, UnicodeDecodeError) as error:
            manifest_errors.append(f"{relative}: 无法按 UTF-8 读取 ({error})")
            rows.append(f"BAD    {relative}")
            continue
        count = count_text(text)
        status = "ok  " if count <= ceiling else "OVER"
        rows.append(f"{status}   {count:>6} / {ceiling:<6} {relative}")
        if count > ceiling:
            failures.append(
                f"{relative}: {count} 字超过 {ceiling} 字上限；"
                f"先搬进 skill 或 note，确实要抬上限就在同一改动里改清单并写理由"
            )
    return rows, manifest_errors, failures


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="常驻文档字数预算门禁：超过上限或文件缺失即失败（非空白字符计数）。",
    )
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST, help="预算清单路径")
    parser.add_argument("--root", type=Path, default=AGENTS_ROOT, help="清单键相对此目录解析，默认 .agents")
    parser.add_argument("--list", action="store_true", help="只打印各行用量，不判失败")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        manifest = read_manifest(args.manifest)
    except ValueError as error:
        print(f"错误：{error}", file=sys.stderr)
        return 2
    rows, manifest_errors, failures = check(args.root, manifest)
    if rows:
        print("\n".join(rows))
    if manifest_errors:
        print("预算清单有问题：", file=sys.stderr)
        for error in manifest_errors:
            print(f"  {error}", file=sys.stderr)
        return 2
    if args.list:
        return 0
    if failures:
        print("verify_doc_budgets 失败：", file=sys.stderr)
        for failure in failures:
            print(f"  {failure}", file=sys.stderr)
        return 1
    print(f"verify_doc_budgets：{len(manifest)} 个常驻文档都在上限内。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
