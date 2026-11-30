# 生成式 AI 安全论文精读

给 Codex 一篇论文 PDF，得到一份中文精读笔记，读懂研究问题、方法、实验、主要结果和局限。脚本帮助提取文字和回查关键结论的出处。

## 安装和使用

准备 Python 3.9 或更高版本。进入仓库目录安装依赖。

```powershell
python -m pip install -r scripts/requirements.txt
```

把 `SKILL.md`、`scripts/`、`references/`、`assets/` 放到 `~/.agents/skills/genai-safety-paper-reader/`。Windows 可以直接用 [复制命令](Windows安装说明.md)。在 Codex 提供 PDF 后输入下面这句。

```text
$genai-safety-paper-reader 用中文精读这篇论文，讲清方法、实验、主要发现和局限。
```

## 回查试跑

精读示例见 [WAVES 笔记](evidence/waves-deep-reading.md)。可用下面的命令复跑其中的原文回查环节。

把 [WAVES v3 PDF](https://arxiv.org/pdf/2401.08573v3) 下载为 `run/waves.pdf`，然后在仓库根目录运行。

```powershell
python -X utf8 scripts/extract_pdf_pages.py "run/waves.pdf" "run/pages.json"
python -X utf8 scripts/check_evidence_card.py "evidence/waves-card.md" "run/pages.json"
```

见 [作业报告](example.md)、[常用提示词](常用提示词.md) 和 [循环账本](loop-ledger.md)。
