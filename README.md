# Vision Training Workflow

用于 Codex 的工业视觉训练 skill，覆盖数据检查、算法选择、模型训练、错例迭代、生产验收与可视化交付。适用于缺陷检测、分割和计数项目，可从已有项目的任意阶段继续。

## 能做什么

- 梳理检测对象、缺陷定义、拍摄条件、设备与验收标准。
- 检查数据和标注，按物料、批次与同源图分组，制定增强和补数方案。
- 根据场景选择算法，支持单模型和多模型流程，记录训练、权重重载与真实推理证据。
- 对照各轮指标与错例，提出并执行可验证的迭代。
- 生成带效果叠图、曲线解读、轮次变化和生产判断的 HTML 报告。
- 通过项目推理适配器，在报告中选图或上传图片，运行已训练模型并查看结果。

## 安装到 Codex

下载仓库后，将包含 `SKILL.md` 的整个目录复制到 `~/.codex/skills/vision-training-workflow`，在新会话中使用。

也可以让 Codex 的 skill-installer 根据本仓库 GitHub 地址安装。

## 使用示例

```text
使用 $vision-training-workflow 检查当前目录的数据与标注，先确认检测目标和验收口径，再进行训练。
```

```text
使用 $vision-training-workflow 对比已有模型的错例，完成一轮迭代，生成带曲线解释和效果对比的报告。
```

```text
使用 $vision-training-workflow 为现有模型接入报告验证区，支持上传原图执行推理。
```

提供项目图片、标注、已有配置与权重，以及已确定的检测目标。运行中会按实际证据记录适用范围和待验收事项。

## 报告与实时验证

生成报告仅依赖 Python 3.10+ 标准库。

```sh
python3 scripts/build_review.py /path/to/report-manifest.json /path/to/report.html
```

数据结构和页面规范见 [可视化训练复盘](references/visual-review.md)。曲线与解释并排展示，窄屏自动纵向排列，图片支持切换和放大。

实时验证需要项目自己的训练权重、推理依赖和适配器。

```sh
python3 scripts/serve_review.py /path/to/report.html --adapter /path/to/project_adapter.py
```

浏览器打开终端给出的本机地址，选择图片并执行推理。适配器接入方式见 [推理接口](references/inference-adapter.md)。训练环境、GPU 和运行库由具体算法决定。

## 目录

| 路径 | 用途 |
| --- | --- |
| SKILL.md | 技能入口和工作流 |
| references/ | 选型、训练、验收、报告与部署规范 |
| scripts/build_review.py | 构建自包含 HTML 报告 |
| scripts/serve_review.py | 本地报告与模型适配器服务 |
| assets/training-review.html | 通用报告模板 |

DigiVision 部署约定单独记录于 [部署包契约](references/release-contract.md)，其他运行环境可按项目实际接口交付。

仓库发布内容由通用技能说明、脚本和页面模板组成。使用者在各自项目中管理数据、标注、训练记录及模型权重。
