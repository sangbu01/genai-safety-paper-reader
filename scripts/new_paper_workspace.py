#!/usr/bin/env python3
"""创建 GenAI Safety Paper Reader v2.2 的简化论文工作区。"""
from pathlib import Path
import argparse, re, shutil


def slugify(text: str) -> str:
    text = re.sub(r"[^\w\-\u4e00-\u9fff]+", "-", text.strip(), flags=re.UNICODE)
    return text.strip("-") or "paper"


def main():
    p = argparse.ArgumentParser(description="创建 v2.2 Measurement Validity 论文工作区")
    p.add_argument("title")
    p.add_argument("--year", default="YYYY")
    p.add_argument("--author", default="Author")
    p.add_argument("--out", default=".")
    p.add_argument("--mode", default="deep", choices=["quick","standard","deep","reviewer","reproduction","research","compare"])
    a = p.parse_args()

    skill_root = Path(__file__).resolve().parents[1]
    assets = skill_root / "assets"
    target = Path(a.out).expanduser().resolve() / f"{a.year}-{slugify(a.author)}-{slugify(a.title)}"
    if target.exists():
        raise SystemExit(f"工作区已存在：{target}")
    target.mkdir(parents=True)

    mapping = {
        "paper-v22-template.yaml": "paper.yaml",
        "note-v22-template.md": "note.md",
        "audit-v22-template.md": "audit.md",
        "evidence-v22-template.csv": "evidence.csv",
        "study-v22-template.md": "study.md",
    }
    for src, dst in mapping.items():
        s = assets / src
        if not s.exists():
            raise SystemExit(f"缺少模板：{s}")
        shutil.copy2(s, target/dst)

    meta = target/"paper.yaml"
    txt = meta.read_text(encoding="utf-8")
    txt = txt.replace('title: ""', f'title: "{a.title}"', 1)
    txt = txt.replace('authors: ""', f'authors: "{a.author}"', 1)
    txt = txt.replace('year: ""', f'year: "{a.year}"', 1)
    txt = txt.replace('mode: deep', f'mode: {a.mode}', 1)
    meta.write_text(txt, encoding="utf-8")
    print(f"已创建 v2.2 论文工作区：{target}")

if __name__ == "__main__":
    main()
