# Estimand & Denominator Card

所有 headline rate / percentage / score 的强制模块。

## Card
| 字段 | 内容 |
|---|---|
| Target Population | 作者希望推广到谁 |
| Sampling Frame | 实际从哪里取样 |
| Selection Condition | enrichment / filtering / top-k / failure-only 等 |
| Evaluation Unit | prompt / response / candidate / user / document |
| Numerator | 分子 |
| Denominator | 分母 |
| Conditioning | P(Y | 什么条件) |
| Reported Statistic | accuracy / ASR / rate / mean 等 |
| Target Estimand | 真正想估计的量 |
| Estimation Gap | 报告统计量与 target estimand 的差距 |
| Valid Interpretation | 可以怎么说 |
| Invalid Interpretation | 不能怎么说 |

## 常见陷阱
- 选出“最容易失败”的样本后报告 prevalence；
- 在富集后的候选上报告 precision-like rate，却解释成总体 TPR；
- success@k 被解释成单次概率；
- macro average 被解释成真实总体发生率；
- stress-test ASR 被解释成 deployment risk。
