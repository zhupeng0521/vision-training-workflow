# 项目推理适配器

在项目目录实现 Python 模块，导出 `infer(request)`。模块加载时初始化项目权重，函数内调用训练时对应的预处理、模型推理和后处理。运行库按项目配置安装。

请求包含 `image` 图片 data URL、`parameters` 参数键值对象、`view` 视角字符串与 `rotated` 布尔值。适配器负责解码图像，检查像素尺寸、参数范围和视角，执行实际推理并生成叠图。

返回 JSON 可序列化对象，包含以下字段。

| 字段 | 含义 |
| --- | --- |
| original | 原图 PNG、JPEG 或 WebP data URL |
| image | 实际推理叠图 data URL |
| counts | 中文指标名称到数值的映射，界面当前按像素数显示 |
| seconds | 本次处理秒数 |

```sh
python3 scripts/serve_review.py /path/to/report.html --adapter /path/to/project_adapter.py
```

打开终端打印的本地地址。服务只监听本机，按顺序执行请求。当前服务提供报告首页与推理 API，报告的项目资料链接可由项目自己的 Web 服务承载。离线文件保留报告阅读和图片放大能力，执行推理需要本地服务。
