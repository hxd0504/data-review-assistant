# 数据号效果复盘助手 MVP

基于 Streamlit 的数据分析工具，用于帮助运营团队快速分析内容数据并生成复盘报告。

## 功能特性

- 📁 支持上传 CSV/Excel 数据文件
- 📊 自动计算核心指标（播放量、互动率、转化率等）
- 🏆 识别 Top/Bottom 内容和特殊案例
- 📝 生成 AI 复盘报告
- 📥 支持下载报告为 Markdown 文件

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 启动应用

```bash
streamlit run app.py
```

启动后在浏览器中访问 `http://localhost:8501`

## 使用说明

1. **上传数据**：点击"Browse files"上传 CSV 或 Excel 文件，或点击"加载示例数据"使用内置示例
2. **查看数据预览**：上传后自动显示数据前 10 行
3. **查看核心指标**：展示内容总数、播放量、互动率、转化率等关键指标
4. **分析案例**：查看 Top 5、Bottom 5、高播放低转化、低播放高转化内容
5. **生成报告**：自动生成 AI 复盘报告，支持下载

## 数据格式要求

### 必填字段

| 字段名 | 类型 | 说明 |
|--------|------|------|
| title | string | 内容标题 |
| publish_date | date | 发布日期 |
| views | int | 播放量 |
| likes | int | 点赞数 |
| comments | int | 评论数 |
| shares | int | 分享数 |
| conversions | int | 转化数 |

### 可选字段

| 字段名 | 类型 | 说明 |
|--------|------|------|
| content_type | string | 内容类型 |
| category | string | 内容分类 |
| tags | string | 标签 |
| platform | string | 发布平台 |
| cost | float | 投放成本 |

### 字段别名

系统自动识别以下别名：
- views → 播放量、阅读量、浏览量
- likes → 点赞数、点赞
- comments → 评论数、评论
- shares → 分享数、转发数
- conversions → 转化数、转化、订单数
- title → 标题、内容标题
- publish_date → 发布日期、日期

## 项目结构

```
Streamlit/
├── app.py                          # Streamlit 主页面
├── src/
│   ├── data_processor.py          # 数据处理模块（加载、校验、指标、案例、报告）
│   ├── utils.py                   # 工具函数（安全除零、数字格式化）
│   ├── mock_llm.py                # Mock AI 模块（模板填充生成分析）
│   └── components/
│       ├── __init__.py
│       ├── file_uploader.py       # 文件上传组件
│       ├── metrics_display.py     # 指标展示组件
│       ├── cases_table.py         # 案例表格组件
│       └── report_viewer.py       # 报告展示组件
├── data/
│   └── sample_data.csv            # 示例数据（模拟数据）
├── docs/
│   ├── requirement.md             # 需求文档
│   └── api_contract.md            # API 接口契约
├── requirements.txt               # 依赖包
└── README.md                      # 本文件
```

> **说明**：当前数据为模拟数据，MVP 阶段不接平台 API。后续可接入公司后台导出数据或平台 API。

## 技术栈

- **前端**：Streamlit
- **数据处理**：pandas + numpy
- **报告生成**：Mock LLM（MVP 阶段）

## 许可证

MIT License
