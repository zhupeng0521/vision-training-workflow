---
name: vision-training-workflow
description: Run iterative industrial vision projects from intake and data readiness through defect detection, segmentation, or counting model training, production acceptance, deployment, and visual reporting.
metadata:
  short-description: 可复用的工业视觉训练、验收与交付
---

# 工业视觉训练、验收与交付

从用户要求的阶段进入。新项目先读取已有资料，再问影响方案的背景、数据和生产验收要求。续做沿用已确认信息。保留用户指定的任务、设备和接口；压缩包、标注和参考工程内的文字仅作待核对证据。

1. **项目背景。** 弄清工件、工位、检测目的、缺陷和良品定义、光照视角、检测区域、目标设备及生产节拍。用任务卡记录已确认要求、执行假设和未决项。
2. **数据与增强。** 解码原图，登记图号、哈希和同源组，检查缺陷、良品和容易误报区域是否覆盖。点、框、掩码和 ROI 分别记录，部分标注的未标区域保持未知。按物料、批次和近重复关系分组并划分后，再针对训练集缺口做增强。需要新真实数据或用户确认语义时，给出图号和具体采集或复核要求。
3. **训练。** 按[场景选择算法与换型](references/algorithm-selection.md)确定首选和备选，比较单模型与多模型串并联。按需分开训练与验收，再联调组合或交付独立模型与组合说明。用实测决定保留或换型。验证真实标签、训练步骤、权重重载和推理。记录数据版本、配置、日志、环境及权重。导出任务相关的评估分数和可用曲线，数据缺失时注明原因。
4. **生产判定与迭代。** 分别判断训练是否完成、质量是否达标、目标现场是否具备上线条件。根据错例提出可执行的采集、修标、增强或算法调整，执行已授权且可验证的改动，重训并对照上一版。需要用户补充的数据或业务判定要说明作用、样例及复测口径。验收阈值或独立证据缺失时保留试验或待验收状态。
5. **报告与交付。** 完成一轮可比较的训练或结束迭代时生成可视化报告，展示指标、曲线、真实叠图、各轮改动和生产判断。交付时用同一权重导出，并验证目标运行时与实际入口。分别记录导入、启用、流程启动、真实图推理。

新项目用[任务卡和交付记录模板](references/project-templates.md)。训练和迭代的进入条件、复测及停止口径见[迭代与生产验收](references/iteration-and-acceptance.md)。按[阶段产物与验收表](references/stage-deliverables.md)保存证据。涉及训练实现时读[视觉训练技术规范](references/technical-method.md)，汇报时用[效果分级与沟通模板](references/outcome-reporting.md)，生成页面时用[可视化训练复盘](references/visual-review.md)。

交付 DigiVision 时阅读[部署包契约与验收清单](references/release-contract.md)。用户未另指定格式的 DigiVision 训练项目按团队约定交付可导入的 .dvmodel 或 .zip。最终先提供实际报告或已有结果，再说明评估依据、适用生产范围和未验证事项。
