# 生成式人工智能安全测评论文精读

给 Codex 一篇生成式 AI 安全测评论文，它会用中文带你读懂作者的研究思路。先从引言里找出作者要解决的问题，再看方法中的关键选择，最后用实验回答两个问题：作者的判断有多少证据支持？这项工作对我自己的研究有什么启发？第一次接触某个方向时，直接给论文即可。

以图像水印论文 WAVES 为例。处理一张图之后，如果检测器认不出水印，同时图片也变得模糊难辨，这个结果有多大意义？带着这个问题读，就容易理解作者为什么把水印检出表现和画质损失画在同一张图上。沿着这张图读下去，还可以继续追问：画质损失达到什么程度，真实用户才会觉得图已经不能用了？[完整精读笔记](evidence/waves-reread/note.md) · [课程实战报告](example.md)

精读笔记保留研究动机、方法与贡献、关键实验、局限和后续问题。涉及关键结论时，笔记给出对应图表和 PDF 页码。已有个人课题时，可以再问一句“这项方法的哪些假设在我的场景里还成立？”

## 安装和使用

准备 Python 3.9 或更高版本。进入仓库目录安装依赖。

```powershell
python -m pip install -r scripts/requirements.txt
```

把 `SKILL.md`、`scripts/`、`references/`、`assets/` 放到 `~/.agents/skills/genai-safety-paper-reader/`。Windows 可以直接用 [复制命令](Windows安装说明.md)。在 Codex 提供 PDF 后输入下面这句。

```text
$genai-safety-paper-reader 用中文带我精读这篇论文。作者看到了什么问题？为什么选择这个方法？选一张关键图表，带我判断实验是否回答了开头的问题。最后说说这篇论文留下了什么值得继续研究。
```

## 使用个人文献库

2.4.0-cn 支持按库内编号或题名继续读。比如，已经理解一篇论文的主线，下一次可以专门追问对自己课题有用的部分。

```text
$genai-safety-paper-reader 读个人库 22 号 XSTest。作者为什么同时设计安全请求和不安全对照请求？如果我要研究中文模型的过度拒答，哪些设计可以借用，哪些需要在中文语境下重新验证？
```

若在自己的机器上首次绑定，在已安装技能的目录中创建 `_local/library.json`。把 `root` 换成本机文献库目录，另外两项填相对于库根的路径。仅用 PDF 精读时可以直接跳过配置。

```json
{
  "root": "D:/我的文献库",
  "catalog": "个人精读/文献清单.md",
  "measurement_index": "个人精读/测评指标对照表.csv"
}
```

| 要做的事 | 用哪个文件 |
|---|---|
| 找回读过的论文 | 打开库中的 `个人精读/文献清单.md`，按编号或题名进入 PDF 和旧笔记。 |
| 写综述、选基线或指标 | 在 `个人精读/测评指标对照表.csv` 筛选任务或指标，核对样本、分母、判分者和阈值。每次精读可合入 1–2 条相关结果，复读时沿用同一论文和结果编号。 |
| 练习组会读图 | 让技能先给图号、物理页码和一道题，等你作答后再核对。需要保存笔记、证据和学习单时，可明确要求「保存完整精读工作区」。 |

2026-11-30 首次整理的个人库有 **83 份精读材料**，其中 **72 份贡献了 74 条已回查本地 PDF 的结果或计分口径**。其余 11 份作为框架、定性研究或规范依据保留在清单中。文献数据保存在个人库，仓库提供技能、模板和公开示例。[总表字段与更新命令](references/measurement-index.md) · [常用提示词](常用提示词.md)

## 验证笔记中的引文（可选）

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

这条命令检查迁移示例卡中的 **3 条短引**是否出现在指定页。要核对完整复读的 **7 条短引**，把第二条命令的卡片路径改为 `evidence/waves-reread/card.md`。再次提取时使用新的 JSON 路径，并将该路径传给核验脚本。

完整命令与输出见[复读记录](evidence/waves-reread/transcript.md)，早期三条短引的迁移测试见[循环账本](loop-ledger.md)。
