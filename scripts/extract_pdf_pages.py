#!/usr/bin/env python3
"""将 PDF 的原始文本按物理页提取到 UTF-8 JSON。"""

import argparse
import hashlib
import io
import json
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description="按顺序提取 PDF 文本，物理页从 1 开始。")
    parser.add_argument("pdf", type=Path, help="有文本层的本地 PDF")
    parser.add_argument("output", type=Path, help="新建的 JSON 路径，所在目录须已存在")
    args = parser.parse_args()

    try:
        from pypdf import PdfReader
        from pypdf.errors import PyPdfError
    except ModuleNotFoundError:
        requirements = Path(__file__).with_name("requirements.txt")
        parser.exit(1, f'缺少 PDF 提取依赖。请执行 python -m pip install -r "{requirements}"\n')

    try:
        pdf_bytes = args.pdf.read_bytes()
        reader = PdfReader(io.BytesIO(pdf_bytes))
        if reader.is_encrypted:
            parser.exit(1, "PDF 已加密。请提供可读取的未加密副本。\n")
        pages = [
            {"page": number, "text": page.extract_text()}
            for number, page in enumerate(reader.pages, start=1)
        ]
    except (OSError, PyPdfError, ValueError, NotImplementedError) as error:
        parser.exit(1, f"无法读取 PDF {args.pdf}\n{error}\n")

    empty_pages = [page["page"] for page in pages if not page["text"].strip()]
    readable_count = len(pages) - len(empty_pages)
    if not readable_count:
        parser.exit(1, f"PDF 共 {len(pages)} 页，0 页有可提取文本。请提供文字版或经 OCR 并人工校订的副本。\n")

    payload = {
        "source": args.pdf.name,
        "sha256": hashlib.sha256(pdf_bytes).hexdigest(),
        "pages": pages,
    }
    content = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    try:
        output = args.output.open("xb")
        try:
            with output:
                output.write(content)
        except OSError:
            args.output.unlink(missing_ok=True)
            raise
    except FileExistsError:
        parser.exit(1, f"输出已存在，请使用新路径 {args.output}\n")
    except OSError as error:
        parser.exit(1, f"无法写入 JSON {args.output}\n{error}\n")

    print(f"PDF 共 {len(pages)} 页，{readable_count} 页有可提取文本。已生成 {args.output}")
    if empty_pages:
        numbers = "、".join(map(str, empty_pages))
        print(f"以下物理页无可提取文本，已保留页码 {numbers}", file=sys.stderr)


if __name__ == "__main__":
    main()
