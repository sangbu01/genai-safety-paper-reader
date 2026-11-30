# 生成式人工智能安全测评论文精读

给 Codex 一篇安全测评论文 PDF，得到一份中文精读笔记。笔记梳理论文测什么风险或能力、测哪些对象、用什么场景和样本、由谁判定以及怎样计分，并说明结果在哪些条件下成立、能推广到哪里。脚本负责逐页提取文字和核对关键结论的原文出处。

## 安装和使用

准备 Python 3.9 或更高版本。进入仓库目录安装依赖。

```powershell
python -m pip install -r scripts/requirements.txt
```

把 `SKILL.md`、`scripts/`、`references/`、`assets/` 放到 `~/.agents/skills/genai-safety-paper-reader/`。Windows 可以直接用 [复制命令](Windows安装说明.md)。在 Codex 提供 PDF 后输入下面这句。

```text
$genai-safety-paper-reader 用中文精读这篇安全测评论文。讲清它测什么、测谁、怎么测，以及结果在什么条件下成立。给关键结论附 PDF 页码。
```

## 回查试跑

WAVES 是图像溯源方向的基准，用于评估能否检测到水印、能否判定水印的用户归属，以及图像质量如何变化。[WAVES 精读笔记](evidence/waves-deep-reading.md)

在仓库根目录创建 `run/`。

```powershell
New-Item -ItemType Directory -Force run | Out-Null
```

将论文 PDF 保存为 `run/waves.pdf`，然后执行提取和核验命令。[WAVES v3 PDF](https://arxiv.org/pdf/2401.08573v3)

```powershell
python -X utf8 scripts/extract_pdf_pages.py "run/waves.pdf" "run/pages.json"
python -X utf8 scripts/check_evidence_card.py "evidence/waves-card.md" "run/pages.json"
```

再次提取时使用新的 JSON 路径，并将该路径传给核验脚本。

见 [作业报告](example.md)、[常用提示词](常用提示词.md) 和 [循环账本](loop-ledger.md)。
