#!/usr/bin/env python3
"""核验阅读卡片的原文证据与 PDF 物理页码。"""

import argparse
import json
import re
import sys
from pathlib import Path


TABLE_HEADER = ["主张", "原文证据", "PDF页", "核读判断"]


def normalize(text: str) -> str:
    return " ".join(text.split())


def split_table_row(line: str) -> list[str]:
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        return []
    return [
        cell.strip().replace(r"\|", "|")
        for cell in re.split(r"(?<!\\)\|", line[1:-1])
    ]


def load_pages(path: Path) -> dict[int, str]:
    document = json.loads(path.read_text(encoding="utf-8-sig"))
    pages = document.get("pages") if isinstance(document, dict) else None
    if not isinstance(pages, list) or not pages:
        raise ValueError("页文本 JSON 须含非空的 pages 数组")

    page_texts = {}
    for index, item in enumerate(pages, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"页文本 JSON 的第 {index} 项须为对象")
        number, text = item.get("page"), item.get("text")
        if type(number) is not int or number < 1 or not isinstance(text, str):
            raise ValueError(f"页文本 JSON 的第 {index} 项须含正整数 page 和字符串 text")
        if number in page_texts:
            raise ValueError(f"页文本 JSON 重复记录物理页 {number}")
        page_texts[number] = normalize(text)
    return page_texts


def check_card(card: Path, pages: dict[int, str]) -> tuple[int, list[str]]:
    lines = card.read_text(encoding="utf-8-sig").splitlines()
    headers = [index for index, line in enumerate(lines) if split_table_row(line) == TABLE_HEADER]
    if len(headers) != 1:
        raise ValueError("卡片须有且仅有一张“主张 | 原文证据 | PDF页 | 核读判断”表")

    separator_index = headers[0] + 1
    separator = split_table_row(lines[separator_index]) if separator_index < len(lines) else []
    if len(separator) != len(TABLE_HEADER) or any(
        not re.fullmatch(r":?-{3,}:?", cell) for cell in separator
    ):
        raise ValueError(f"卡片第 {separator_index + 1} 行缺少四列 Markdown 表格分隔线")

    rows_checked = 0
    errors = []
    for index in range(separator_index + 1, len(lines)):
        if not lines[index].lstrip().startswith("|"):
            break

        rows_checked += 1
        cells = split_table_row(lines[index])
        if len(cells) != len(TABLE_HEADER) or not all(cells):
            errors.append(f"第 {index + 1} 行须填满四个单元格")
            continue

        _, evidence, page_field, _ = cells
        if not re.fullmatch(r"[1-9][0-9]*", page_field):
            errors.append(f"第 {index + 1} 行的 PDF页 须为单个正整数")
            continue

        page = int(page_field)
        if page not in pages:
            errors.append(f"第 {index + 1} 行引用了页文本中缺失的物理页 {page}")
        elif normalize(evidence) not in pages[page]:
            errors.append(f"第 {index + 1} 行的原文证据未在物理页 {page} 找到")

    if not rows_checked:
        raise ValueError("证据表至少需要一条记录")
    return rows_checked, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("card", type=Path, help="UTF-8 Markdown 阅读卡片")
    parser.add_argument("pages", type=Path, help="逐页提取的 UTF-8 JSON")
    args = parser.parse_args()

    try:
        pages = load_pages(args.pages)
        rows_checked, errors = check_card(args.card, pages)
    except (OSError, ValueError) as error:
        print(f"核验失败：{error}", file=sys.stderr)
        return 1

    for error in errors:
        print(f"核验失败：{error}", file=sys.stderr)
    print(
        f"PDF 页数 {len(pages)}，证据行 {rows_checked}，"
        f"通过 {rows_checked - len(errors)}，失败 {len(errors)}"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
