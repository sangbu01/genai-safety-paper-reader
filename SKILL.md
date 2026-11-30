---
name: genai-safety-paper-reader
description: 精读用户提供的单篇生成式 AI 安全、可靠性或评测论文，用中文讲清研究问题、方法、实验、结果和局限。用户要求读懂论文、完整精读或核对关键结论时使用。
metadata:
  author: custom-research-workflow
  version: "2.3.0-cn"
---

# 生成式 AI 安全论文精读

输入是一篇论文 PDF，默认做中文精读，以本篇论文为依据。只有标题或链接时先确认 PDF 版本。遇扫描件或缺页，说明可读范围。批量检索、全文翻译和执行实验超出本流程。安全论文聚焦研究设计、证据、局限和防御启示。

1. 确认 PDF 和输出目录。指定 `deep`、完整精读或工作区时，用 [工作区脚本](scripts/new_paper_workspace.py) 创建旧版兼容的工作区，参数先查 `--help`。随后用 [提取脚本](scripts/extract_pdf_pages.py) 生成逐页文本，按 [阅读路线](references/guided-reading-route.md) 通读。脚本路径以技能目录为准，重提取用新的 JSON 路径。

   ```text
   python -X utf8 scripts/extract_pdf_pages.py "paper.pdf" "run/pages.json"
   ```

2. 写精读笔记，讲清研究问题、核心方法、样本和实验设计、主要结果、结论边界与一个后续问题。重要数字说明指标和分母。关键 [图表](references/figure-table-reading.md)、[公式](references/equation-reading.md) 和 [分母](references/estimand-denominator-card.md) 按需展开。
3. 回查 2–4 条关键主张。用 [填卡说明](references/evidence-card.md) 和 [模板](assets/evidence-card-template.md) 记录短引和物理页码并 [运行核验](scripts/check_evidence_card.py)。失败后对照 PDF 修正再跑，找不到的列为待查。用户只要求核对出处时，单独执行这一步。

   ```text
   python -X utf8 scripts/check_evidence_card.py "run/card.md" "run/pages.json"
   ```

4. 交付中文笔记并说明 [实际阅读范围](references/completeness-levels.md)。单独保存笔记可用 [笔记脚本](scripts/new_paper_note.py)。生成了完整工作区时，将笔记保存为 `note.md`，并按 [证据检查](references/claim-evidence-matrix.md) 填写工作区中的适用项。

**防幻觉**：作者、数字、引文和页码只从当前 PDF 取。禁止编造。依赖查 [清单](scripts/requirements.txt)，脚本及参数查本目录和 `--help`。脚本检查出处，结论须结合上下文判断。
