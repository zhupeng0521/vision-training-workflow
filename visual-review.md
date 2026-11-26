# 可视化训练复盘

用户希望查看训练过程、效果图或复盘页面时，复用报告模板。页面展示真实训练产物，按项目保存在工作区。技能目录仅保留通用模板和构建器。

1. 从数据清单、标注清单、运行配置、评估记录和实际叠图提取信息。用样例中的原图、基线和当前结果对齐同一张输入图。缺少某个阶段时保留实际已有的列。
2. 把确认样本、候选标注和模型预测标明。指标交代分母、测试来源及范围。分别记录局部覆盖、全图误报及部署验证，按实际证据填写。
3. 把页面数据写成 JSON，用以下命令生成离线 HTML。相对图片路径以 JSON 所在目录为基准。HTML 内嵌 PNG、JPG 或 WebP 图片。来源链接相对于输出 HTML 解析，使用项目内可访问的路径。外发前复核图片和数据范围。

```sh
python3 scripts/build_review.py /path/to/report-manifest.json /path/to/review.html
```

模板数据字段为：

- `project`、`title`、`status`、`summary`、`comparisonNote`、`evaluationNote`、`footer` 为文本。
- `stats`、`facts`、`decisions` 为 [标题或数值, 说明] 二元组数组，顺序按照页面语义排列。统计卡为 [数值, 标题]。
- `dataset`、`annotation`、`conclusions` 为文本数组。
- `samples` 为 {name, note, images} 对象数组。images 为 [标题, 图片路径] 二元组数组，通常依次放原图、基线、当前结果。没有复测图片时用空数组。
- `gallery` 为 [图片说明, 图片路径] 数组。全图合并页与局部缺陷图可同时加入。
- `legend` 为 [中文类别名称, 色值] 数组。
- `metrics` 为 {label, previous, current} 数组。数值用 0–100 表示百分比，缺测用 null。evaluationNote 写入版本、指标和分母。如果阶段只适用其他指标，调整页面标题或使用事实区，避免复用错误标题。
- 可选 `highlights` 为最多三条关键结果，每条为 [指标, 结果, 可选 warning]。完整结论放在可展开的详情。
- `sources` 为 [链接文字, 目标路径] 数组。

生成后复核至少一个样图切换、局部放大、窄屏布局及来源链接。用户要求页面重新设计时遵循其指定的设计技能与视觉规范。

可选 charts 为图表对象数组。每项包含 title、note，可选 unit、range、xTitle、xLabels，以及 series。每条序列使用 {label, points}，points 为 [轮次或版本序号, 实测值] 数组。未测可留空 series 并填写 empty。仅从实际日志读取逐轮损失。整图精确率需结合完整真值，局部像素覆盖要标明范围。


可选 algorithms 为 {name, status, fit, evidence, switchWhen} 对象列表，记录选型和换型条件。可选 validation 包含 note、parameters 和 samples。parameters 为 {label, options, default}，数值参数按固定顺序定义。samples 为 {name, source, original, runs}，其中 runs 为 {values, image, counts}。values 对应同序参数，counts 为中文指标到实际数值的映射。原图和预测使用真实图片路径。离线页面只能显示已实跑的组合；如需用户上传任意图片并即时推理，使用已验证的本地或目标运行时入口。

可选 plans 为训练方案列表。每项包含 type、title、status、fit、steps 与 verification。steps 为 {name, input, output, status} 数组。组合方案说明串行依赖、并行分支、汇总和异常处理，以及各节点和整链分别验证到了哪一步。

每轮报告先给效果结论、能否生产及效果不足时的下一步，再给分数、曲线和图片。用 roundGroups 生成每轮效果梯度，按相同评估口径组织。每组包含 title、scope、rounds 及可选 trend。rounds 每项包含 name、score、verdict、change、next，可加实测 preview。trend 使用与 charts 相同的序列结构，只连接同批同指标口径的轮次。范围、指标或阈值不可直接比较的版本另列或标明历史参考。训练轮次损失曲线与跨版本效果梯度分别呈现。

## 页面布局

推荐顺序为项目概况、关键结果与生产判断、效果对比、每轮变化、评估与曲线、数据与标注、方案与算法、验证测试、交付。图片对比通栏，方案与算法并排，窄屏沿 DOM 顺序排列。

图表采用左侧曲线、右侧解读的双栏布局，窄屏纵向排列。每条实测曲线提供轴含义、单位和 explanation 趋势解读，说明变化幅度、指标方向及评估范围。缺测项显示原因。

## 实时模型验证

用 scripts/serve_review.py 启动报告与项目模型适配器。适配器契约见 [推理接口](inference-adapter.md)。验证区支持样图、上传、参数、视角、执行状态、错误反馈和耗时。validation.parameters 每项可用 key 标识模型参数。validation.views 为 [值, 名称] 数组，样图可设置 view 和 rotated。样图若使用缩小图片，需要说明尺寸与效果差异。按项目真实权重实现适配器，并通过页面上传入口验证推理。
