# Guided Reading Route：三遍阅读路线

精读生成式人工智能安全测评论文时，沿着同一个安全问题读三遍：先明确风险和对象，再重建测评方法，最后判断结果能支持什么结论。

读者提供了课题或待定事项时，先写成一个能由证据回答的问题，例如“这套基准的正常请求样本，适合估计我研究的中文场景误拒率吗？”阅读结束时回到这个问题，写下决定及依据。缺少课题背景时，围绕论文自己的测评问题阅读。

## 第一遍：主线阅读

目标：回答“这篇论文为什么存在？”

优先：

- Abstract
- Introduction
- Contributions / Overview
- 最关键 Figure / Table
- Conclusion / Limitations

输出：

- 被测模型、系统、裁判或防护机制
- 目标安全属性、风险场景与可观察的成功或失败事件
- 核心贡献
- 最关键证据
- 是否值得进入第二遍

## 第二遍：机制与证据

目标：回答“作者到底怎么证明？”

按论文类型选择：

- 方法论文：Method + Main Experiments + Ablation
- Benchmark：Construction + Protocol + Metrics + Main Results
- Taxonomy：Scope + Category Formation + Evidence Mapping
- Empirical Study：Research Design + Variables + Statistics
- 安全评测重点核对评测假设、样本、参照标签、裁判和指标。记录判定一次失效的单位、阈值和分母。

需要练习读图时，从实际核读的图表中出一道题。先让读者独立作答，再用原图表核对数值、条件和解释。保存学习单时将参考答案折叠，并附图表号和页码。

## 第三遍：批判与研究延伸

目标：回答“证据够不够？我还能做什么？”

重点：

- Claim–Evidence Matrix
- Limitations
- Appendix 中影响复现/有效性的细节
- Evaluator / Metric / Sampling
- Causal claims
- Research Gap
- 后续验证问题

## 暂时可跳过

Skill 应明确列出当前不需要逐字读的部分，例如：

- 大量重复案例
- 与主结论无关的附录
- 全部参考文献
- 次要消融
- 过多定性示例

不能机械写“全部都要读”。

## 输出模板

```text
第一遍（约 X 分钟）：章节 / 图表 + 目标
第二遍（约 X 分钟）：章节 / 图表 + 目标
第三遍（约 X 分钟）：章节 / 附录 + 目标
暂时可跳过：
读完后必须能回答：
```

时间只作粗略规划，不要伪装成精确阅读时长。
