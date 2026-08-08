# 林火识别与态势研判系统

一个用于本科毕业设计的可运行原型：上传林区图片，执行实际像素分析或可选 YOLO 推理，生成火焰/烟雾候选区域，并把结果记录到地图和事件台账。

## 真实性说明

- `docs/林火识别文献综述与系统方案.docx` 收录 15 篇带 DOI 的真实文献；元数据来源和核验规则见 `docs/literature-sources.md`。
- 默认“像素规则基线”会处理图片像素，但它不是深度学习模型，不能替代现场确认或正式预警。
- 外部论文的准确率只用于文献阅读，不能作为本项目实验结果。
- 使用 YOLO 前，必须记录模型权重来源、许可、数据集、类别和本项目评估结果。

## 快速启动

### 后端

```powershell
cd backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

健康检查：`http://127.0.0.1:8000/health`。接口文档：`http://127.0.0.1:8000/docs`。

### 前端

```powershell
cd frontend
$env:PATH = "C:\Users\dell\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin;" + $env:PATH
pnpm run dev
```

访问 `http://127.0.0.1:5173`。开发代理会把 `/api` 与 `/uploads` 转发到后端。

## 使用流程

1. 在左侧选择一张 JPG、PNG 或 WebP 图片。
2. 填写地点、纬度与经度。
3. 点击“开始识别并定位”。
4. 在右侧查看标注图与候选区域，在中间地图查看事件位置。
5. 人工选择“确认事件”或“排除误报”，再按需导出 CSV。

## 可选 YOLO 模型

默认依赖不包含 `ultralytics` 和任何模型权重。要启用经真实数据训练的权重，安装与权重版本匹配的 `ultralytics` 后配置：

```powershell
$env:DETECTOR_MODE = "yolo"
$env:YOLO_MODEL_PATH = "D:\path\to\verified-fire-smoke.pt"
```

权重文件不得以“通用林火高精度模型”描述，除非有本项目数据、类别、许可和评估报告支持。

## 文档与测试

- 文献综述：`docs/林火识别文献综述与系统方案.docx`
- 系统架构：`docs/系统架构说明.md`
- 后端测试：`cd backend; .\.venv\Scripts\python.exe -m pytest -q`
- 前端构建：`cd frontend; pnpm run build`

Word 文档已完成结构性检查。当前环境未安装 LibreOffice，因此无法执行 DOCX 到 PNG 的视觉渲染检查；在最终提交学校前，应在安装 LibreOffice 或 Word 的环境中打开并逐页确认分页、表格、字体和页脚。

## 扩展功能与密钥

- 事件台账支持地点/编号搜索、风险筛选和复核状态筛选，筛选后的事件同步反映到地图。
- 已配置高德 Web JS API Key 时，地图支持标准图与卫星图切换；未配置时自动回退到 Leaflet/OpenStreetMap。
- 环境辅助区通过 Open-Meteo 获取所选事件坐标的当前温度、湿度、风速和风向，无需 API Key；网络不可用时显示未获取，不填充演示天气。
- 模型评估区只显示已完成并可复现的评估结果。当前基线未连接标注数据集，因此 Precision、Recall、F1 和 mAP 显示为“未评估”。

当前需要的 Key：仅高德 `VITE_AMAP_KEY`，写入 `frontend/.env.local`。气象功能暂不需要额外 Key。上线部署前请在高德控制台配置域名白名单，避免公开 Key 被滥用。
