# WAVES 论文证据卡

- PDF 文件：86_WAVES_2401.08573.pdf，arXiv:2401.08573v3（2024-06-07）
- 文本提取：37 个物理页均有可提取文本
- 研究问题：WAVES 用什么参考样本和指标衡量图像水印鲁棒性？

| 主张 | 原文证据 | PDF页 | 核读判断 |
| --- | --- | --- | --- |
| 作者报告，三套非水印参考数据各含 5000 张参考图像及提示词。 | DiffusionDB, MS-COCO, and DALL·E3, each comprising 5000 reference images and prompts. | 18 | 5000 是每套参考集的规模。结论限于论文使用的参考样本和筛选条件。 |
| 作者使用八项图像质量指标。 | employing 8 quality metrics. | 3 | 不同质量指标需经归一化与聚合，聚合结果受指标和归一化口径影响。 |
| 作者把图像质量和固定低误报率下的水印检出表现一起评估。 | our metric incorporates image quality alongside TPR@0.1% FPR. | 2 | 水印检测的工作点为 FPR 0.1%，TPR 按此工作点计算。部署时仍需用部署数据校准。 |

## 待查项

参考图像的筛选和分布差异会怎样影响排序，需要另做对照。
