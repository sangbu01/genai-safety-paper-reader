# 生成式人工智能安全测评论文精读

给 Codex 一篇安全测评论文，再告诉它你正在做的研究决定，例如「设计中文误拒答评测时，部分拒答该怎样计分？」技能会用中文说明作者测了谁、用了哪些样本、由谁判分，以及结果能支持什么结论。关键数字附 PDF 物理页码和图表号，方便写综述或准备组会时回查。

**2.4.0-cn** 支持按个人库编号或题名找论文，把不同论文的指标放进同一张对照表，也可以用关键图表做一道先答后核的自测。[WAVES 实战使用报告](example.md)

## 安装和使用

准备 Python 3.9 或更高版本。进入仓库目录安装依赖。

```powershell
python -m pip install -r scripts/requirements.txt
```

把 `SKILL.md`、`scripts/`、`references/`、`assets/` 放到 `~/.agents/skills/genai-safety-paper-reader/`。Windows 可以直接用 [复制命令](Windows安装说明.md)。在 Codex 提供 PDF 后输入下面这句。

```text
$genai-safety-paper-reader 用中文精读这篇安全测评论文。讲清它测什么、测谁、怎么测，以及结果在什么条件下成立。给关键结论附 PDF 页码。
```

## 使用个人文献库

绑定后可以在 Codex 里用编号提出研究问题。

```text
$genai-safety-paper-reader 读个人库 22 号 XSTest。我在设计中文误拒答评测，请查完全拒答与部分拒答各怎么计分，给出原表位置，再把可借用的判分规则和需要在中文样本上验证的问题写进笔记。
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

这条命令检查迁移示例卡中的 **3 条短引**是否出现在指定页。要核对完整复读的 **7 条短引**，把第二条命令的卡片路径改为 `evidence/waves-reread/card.md`。再次提取时使用新的 JSON 路径，并将该路径传给核验脚本。

完整命令与输出见[复读记录](evidence/waves-reread/transcript.md)，早期三条短引的迁移测试见[循环账本](loop-ledger.md)。
