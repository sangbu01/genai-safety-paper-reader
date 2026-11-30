#!/usr/bin/env python3
"""创建一份中文论文精读笔记。"""
from pathlib import Path
import argparse, re


def slugify(text: str) -> str:
    text = re.sub(r"[^\w\-\u4e00-\u9fff]+", "-", text.strip(), flags=re.UNICODE)
    return text.strip("-") or "paper"


def main():
    p = argparse.ArgumentParser(description="创建中文论文笔记")
    p.add_argument("title")
    p.add_argument("--year", default="YYYY")
    p.add_argument("--author", default="Author")
    p.add_argument("--out", default=".")
    a = p.parse_args()

    skill_root = Path(__file__).resolve().parents[1]
    template = skill_root / "assets" / "note-v22-template.md"
    out = Path(a.out).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    target = out / f"{a.year}-{slugify(a.author)}-{slugify(a.title)}.md"
    if target.exists():
        raise SystemExit(f"目标文件已存在：{target}")

    body = template.read_text(encoding="utf-8")
    header = f"# {a.title}\n\n- 作者：{a.author}\n- 年份：{a.year}\n- Skill：GenAI Safety Paper Reader\n\n"
    # 去掉模板自己的一级标题，避免重复
    if body.startswith("# "):
        body = body.partition("\n")[2].lstrip("\n")
    target.write_text(header + body, encoding="utf-8")
    print(f"已创建论文笔记：{target}")

if __name__ == "__main__":
    main()
