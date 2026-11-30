# WAVES 本地精读实测摘录

这是一次代理执行的中文精读。请求由上级任务提供，记录摘自本轮运行。时间为 UTC+08:00，只保留运行目录下的相对路径。

**输入请求**

> 用中文精读这篇生成式人工智能安全测评论文。它怎么评估图像水印的检测和用户归属？请核对参考集规模、画质指标数量，以及画质与检出表现如何联合评估。

**材料与启动**　2026-11-30 21:35:18 记录本机时间，核读技能文件。输入 86_WAVES_2401.08573.pdf 在临时目录内取别名 paper.pdf；SHA-256 为 2b504ca5a8ac7c56b889274f374ca048f86d7ddca663d887252d22cb79ab0b0b。未使用仓库旧样例。

**逐页提取**　2026-11-30 21:36:08.111 至 21:36:09.293，退出码 0。

```text
> python -X utf8 skill/scripts/extract_pdf_pages.py paper.pdf run/pages.json
PDF 共 37 页，37 页有可提取文本。已生成 run\pages.json
```

**核读**　运行以下命令检查版式与图表；另从 pages.json 核查逐页文本。图 7 和图 9 的坐标、候选用户数以及表 3 样例数字经页面图片核读。21:37:38 定位到第 8 页与第 17 页归属口径的差异。正文的 100 或 100 万用户准确率，无法和附录的 1,000 用户 TPR 工作点逐项对应。此差异保留在笔记及证据卡中。

```powershell
pdftotext -layout paper.pdf run/layout.txt
pdftoppm -f 7 -l 8 -scale-to 1400 -png paper.pdf run/fig
python -X utf8 skill/scripts/new_paper_note.py WAVES --year 2024 --author An --out run
Rename-Item -LiteralPath 'run/2024-An-WAVES.md' -NewName 'note.md'
```

**短引校验**　2026-11-30 21:39:15.608 至 21:39:15.757，退出码 0。

```text
> python -X utf8 skill/scripts/check_evidence_card.py run/card.md run/pages.json
PDF 页数 37，证据行 7，通过 7，失败 0
```

**结果**　run/note.md 回答检测、归属、参考样本和画质合成问题；run/card.md 记录七条证据及页码。启动计时至短引校验结束约 3 分 57 秒。本轮未观察到提取或校验错误，未收到真人反馈。
