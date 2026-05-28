# 数据号效果复盘助手 MVP - API 接口契约

## 概述

本文档定义前端（Streamlit 页面）调用后端（数据处理模块）的函数接口规范。所有接口均为同步函数，返回值统一使用字典格式。

**模块位置**：`src/data_processor.py`

---

## 1. load_data(file_or_path)

### 功能描述
加载 CSV 或 Excel 文件，返回 DataFrame。

### 函数签名
```python
def load_data(file_or_path: Union[str, Path, UploadedFile]) -> Dict[str, Any]
```

### 参数说明

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| file_or_path | str / Path / UploadedFile | 是 | 文件路径或 Streamlit UploadedFile 对象 |

### 返回值

**成功时**：
```python
{
    "success": True,
    "data": pd.DataFrame,  # 原始数据
    "rows": int,           # 行数
    "columns": int,        # 列数
    "message": "数据加载成功"
}
```

**失败时**：
```python
{
    "success": False,
    "data": None,
    "message": "错误描述信息"
}
```

### 异常情况

| 场景 | 返回 message |
|------|--------------|
| 文件不存在 | "文件不存在：{path}" |
| 文件格式不支持 | "不支持的文件格式，请上传 CSV 或 Excel 文件" |
| 文件为空 | "文件为空，没有数据" |
| 解析失败 | "文件解析失败：{具体错误}" |

### 调用示例

```python
# Streamlit 文件上传
uploaded_file = st.file_uploader("上传数据文件", type=["csv", "xlsx"])
if uploaded_file:
    result = load_data(uploaded_file)
    if result["success"]:
        df = result["data"]
    else:
        st.error(result["message"])

# 本地文件路径
result = load_data("data/sample_data.csv")
```

---

## 2. validate_columns(df)

### 功能描述
校验 DataFrame 是否包含必填字段，自动进行字段别名映射。

### 函数签名
```python
def validate_columns(df: pd.DataFrame) -> Dict[str, Any]
```

### 参数说明

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| df | pd.DataFrame | 是 | 由 load_data 返回的 DataFrame |

### 返回值

**校验通过**：
```python
{
    "success": True,
    "df": pd.DataFrame,           # 字段名已标准化的 DataFrame
    "column_mapping": dict,        # 原始字段名 -> 标准字段名的映射
    "missing_optional": list,      # 缺失的可选字段列表
    "message": "字段校验通过"
}
```

**校验失败**：
```python
{
    "success": False,
    "df": None,
    "missing_required": list,      # 缺失的必填字段列表
    "message": "缺少必填字段：{字段列表}"
}
```

### 必填字段列表

```python
REQUIRED_COLUMNS = ["title", "publish_date", "views", "likes", "comments", "shares", "conversions"]
```

### 字段别名映射

```python
FIELD_ALIASES = {
    "views": ["播放量", "阅读量", "浏览量", "view_count", "pv"],
    "likes": ["点赞数", "点赞", "like_count"],
    "comments": ["评论数", "评论", "comment_count"],
    "shares": ["分享数", "转发数", "share_count"],
    "conversions": ["转化数", "转化", "conversion_count", "订单数"],
    "title": ["标题", "内容标题", "content_title"],
    "publish_date": ["发布日期", "日期", "date", "created_at"],
}
```

### 别名映射实现规则

**映射方式**：自动重命名 DataFrame 列名
- 如果用户文件包含别名列（如"播放量"），自动重命名为标准列名（"views"）
- 返回的 `column_mapping` 字典记录原始列名到标准列名的映射关系

**别名冲突处理**：
- 如果用户文件同时包含标准列名和别名列（如同时有"views"和"播放量"），优先使用标准列名
- 别名列保留原样，不进行重命名
- 在 `message` 中提示："检测到重复字段：{字段名}，已使用标准字段"

**匹配规则**：
- 别名匹配不区分大小写
- 别名匹配会去除前后空格

### 调用示例

```python
result = validate_columns(df)
if result["success"]:
    df = result["df"]  # 使用标准化后的 DataFrame
    st.success(result["message"])
    if result["missing_optional"]:
        st.warning(f"以下可选字段缺失，部分功能可能受限：{result['missing_optional']}")
else:
    st.error(result["message"])
```

---

## 3. compute_metrics(df)

### 功能描述
计算核心指标汇总，包括总量、均值、中位数、极值、比率等。

### 函数签名
```python
def compute_metrics(df: pd.DataFrame) -> Dict[str, Any]
```

### 参数说明

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| df | pd.DataFrame | 是 | 由 validate_columns 返回的标准 DataFrame |

### 返回值

```python
{
    "success": True,
    "metrics": {
        "summary": {
            "total_content": int,           # 内容总数
            "date_range": (str, str),       # (最早日期, 最晚日期)
            "total_views": int,             # 总播放量
            "total_likes": int,             # 总点赞数
            "total_comments": int,          # 总评论数
            "total_shares": int,            # 总分享数
            "total_conversions": int,       # 总转化数
            "total_interactions": int,      # 总互动量
        },
        "averages": {
            "avg_views": float,             # 平均播放量
            "avg_likes": float,             # 平均点赞数
            "avg_comments": float,          # 平均评论数
            "avg_shares": float,            # 平均分享数
            "avg_conversions": float,       # 平均转化数
            "avg_interactions": float,      # 平均互动量
        },
        "medians": {
            "median_views": float,          # 播放量中位数
            "median_likes": float,          # 点赞数中位数
            "median_comments": float,       # 评论数中位数
            "median_shares": float,         # 分享数中位数
            "median_conversions": float,    # 转化数中位数
        },
        "extremes": {
            "max_views": int,               # 最大播放量
            "min_views": int,               # 最小播放量
            "max_views_title": str,         # 最大播放量内容标题
            "min_views_title": str,         # 最小播放量内容标题
        },
        "rates": {
            "avg_engagement_rate": float,   # 平均互动率
            "avg_conversion_rate": float,   # 平均转化率
        },
        "percentiles": {
            "views_p25": float,             # 播放量 25 分位
            "views_p75": float,             # 播放量 75 分位
            "conversion_rate_p25": float,   # 转化率 25 分位
            "conversion_rate_p75": float,   # 转化率 75 分位
        }
    },
    "message": "指标计算完成"
}
```

### 计算公式

| 指标 | 公式 | 除零处理 |
|------|------|----------|
| 互动率 | (likes + comments + shares) / views | views=0 时返回 0.0 |
| 转化率 | conversions / views | views=0 时返回 0.0 |
| 总互动量 | likes + comments + shares | 无除零风险 |

### 边界情况处理

**除零场景**：
- 当 `views=0` 时，`engagement_rate` 和 `conversion_rate` 均返回 `0.0`，不返回 NaN 或 None
- 原因：播放量为 0 表示内容未被展示，互动率和转化率无意义，统一返回 0 便于后续计算

**小数据集场景**（数据行数 < 4）：
- P25/P75 分位数使用 pandas 默认的线性插值方法计算
- 如果数据行数为 1，P25 = P75 = 该唯一值
- 如果筛选结果为空（无符合条件的案例），返回空 DataFrame，`case_counts` 对应计数为 0

### 调用示例

```python
result = compute_metrics(df)
if result["success"]:
    metrics = result["metrics"]
    col1, col2, col3 = st.columns(3)
    col1.metric("总播放量", f"{metrics['summary']['total_views']:,}")
    col2.metric("平均互动率", f"{metrics['rates']['avg_engagement_rate']:.2%}")
    col3.metric("平均转化率", f"{metrics['rates']['avg_conversion_rate']:.2%}")
```

---

## 4. identify_cases(df)

### 功能描述
识别 Top/Bottom 内容和异常样本。

### 函数签名
```python
def identify_cases(df: pd.DataFrame, top_n: int = 5, bottom_n: int = 5) -> Dict[str, Any]
```

### 参数说明

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| df | pd.DataFrame | 是 | - | 由 validate_columns 返回的标准 DataFrame |
| top_n | int | 否 | 5 | Top 内容数量 |
| bottom_n | int | 否 | 5 | Bottom 内容数量 |

### 返回值

```python
{
    "success": True,
    "cases": {
        "top_content": pd.DataFrame,           # Top N 内容
        "bottom_content": pd.DataFrame,        # Bottom N 内容
        "high_views_low_conversion": pd.DataFrame,   # 高播放低转化
        "low_views_high_conversion": pd.DataFrame,   # 低播放高转化
    },
    "case_counts": {
        "top_count": int,
        "bottom_count": int,
        "high_views_low_conversion_count": int,
        "low_views_high_conversion_count": int,
    },
    "thresholds": {
        "views_p25": float,
        "views_p75": float,
        "conversion_rate_p25": float,
        "conversion_rate_p75": float,
    },
    "message": "案例识别完成"
}
```

### 筛选逻辑

| 案例类型 | 筛选条件 |
|----------|----------|
| Top 内容 | 按 views 降序，取前 top_n 条 |
| Bottom 内容 | 按 views 升序，取前 bottom_n 条 |
| 高播放低转化 | views > P75 且 conversion_rate < P25 |
| 低播放高转化 | views < P25 且 conversion_rate > P75 |

### DataFrame 列定义

所有返回的 DataFrame 包含以下列：
```python
["title", "publish_date", "views", "likes", "comments", "shares", "conversions",
 "interactions", "engagement_rate", "conversion_rate"]
```

**计算字段定义**：

| 字段 | 计算公式 | 除零处理 |
|------|----------|----------|
| interactions | likes + comments + shares | 无除零风险 |
| engagement_rate | interactions / views | views=0 时返回 0.0 |
| conversion_rate | conversions / views | views=0 时返回 0.0 |

### 调用示例

```python
result = identify_cases(df, top_n=5, bottom_n=5)
if result["success"]:
    cases = result["cases"]
    st.subheader("Top 5 内容")
    st.dataframe(cases["top_content"])
    st.subheader("高播放低转化")
    st.dataframe(cases["high_views_low_conversion"])
```

---

## 5. generate_report(summary, cases)

### 功能描述
根据指标汇总和案例数据，生成固定结构的 Markdown 复盘报告。

### 函数签名
```python
def generate_report(summary: Dict[str, Any], cases: Dict[str, Any]) -> Dict[str, Any]
```

### 参数说明

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| summary | dict | 是 | compute_metrics 返回的 metrics 字段 |
| cases | dict | 是 | identify_cases 返回的 cases 字段 |

### 返回值

**成功时**：
```python
{
    "success": True,
    "report": str,               # Markdown 格式的复盘报告
    "report_sections": list,     # 报告各章节标题列表
    "message": "报告生成完成"
}
```

**失败时**：
```python
{
    "success": False,
    "report": None,
    "message": "报告生成失败：{具体错误}"
}
```

### 报告结构

```
# 数据号效果复盘报告

## 一、数据概览
{数据概览内容}

## 二、Top 内容分析
{Top 内容表格}
共性特征：{特征分析}

## 三、Bottom 内容分析
{Bottom 内容表格}
问题分析：{问题分析}

## 四、异常样本分析

### 4.1 高播放低转化
{高播放低转化表格}
可能原因：{原因分析}

### 4.2 低播放高转化
{低播放高转化表格}
可复制点：{可复制点分析}

## 五、优化建议
{优化建议列表}

## 六、下一步行动
{行动项列表}
```

### Mock LLM 说明

MVP 阶段使用模板填充方式生成报告，不调用真实 LLM。模板中的分析内容基于规则生成。

### 报告下载说明

报告下载功能由**前端窗口**实现，不涉及后端接口：
- 前端使用 `st.download_button` 组件实现下载
- 下载文件格式为 `.md`（Markdown）
- 下载文件名默认为 `复盘报告_{日期}.md`
- 报告内容直接使用 `generate_report` 返回的 `report` 字符串

### 调用示例

```python
metrics_result = compute_metrics(df)
cases_result = identify_cases(df)

if metrics_result["success"] and cases_result["success"]:
    report_result = generate_report(
        summary=metrics_result["metrics"],
        cases=cases_result["cases"]
    )
    if report_result["success"]:
        st.markdown(report_result["report"])
        st.download_button(
            "下载报告",
            report_result["report"],
            file_name="复盘报告.md",
            mime="text/markdown"
        )
```

---

## 6. 完整调用流程

```python
import streamlit as st
from src.data_processor import load_data, validate_columns, compute_metrics, identify_cases, generate_report

st.title("数据号效果复盘助手")

# Step 1: 数据加载
uploaded_file = st.file_uploader("上传数据文件", type=["csv", "xlsx"])
if uploaded_file:
    load_result = load_data(uploaded_file)
    if not load_result["success"]:
        st.error(load_result["message"])
        st.stop()
    df = load_result["data"]

    # Step 2: 字段校验
    validate_result = validate_columns(df)
    if not validate_result["success"]:
        st.error(validate_result["message"])
        st.stop()
    df = validate_result["df"]

    # Step 3: 指标计算
    metrics_result = compute_metrics(df)
    if not metrics_result["success"]:
        st.error(metrics_result["message"])
        st.stop()

    # Step 4: 案例识别
    cases_result = identify_cases(df)
    if not cases_result["success"]:
        st.error(cases_result["message"])
        st.stop()

    # Step 5: 报告生成
    report_result = generate_report(
        summary=metrics_result["metrics"],
        cases=cases_result["cases"]
    )
    if report_result["success"]:
        st.markdown(report_result["report"])
    else:
        st.error(report_result["message"])
```

---

## 7. 错误码规范

| 错误码 | 含义 | 处理建议 |
|--------|------|----------|
| SUCCESS | 操作成功 | - |
| FILE_NOT_FOUND | 文件不存在 | 检查文件路径 |
| FILE_FORMAT_ERROR | 文件格式错误 | 检查文件类型 |
| FILE_EMPTY | 文件为空 | 重新上传 |
| MISSING_COLUMNS | 缺少必填字段 | 检查数据格式 |
| DATA_TYPE_ERROR | 数据类型错误 | 检查数据格式 |
| CALCULATION_ERROR | 计算错误 | 检查数据质量 |

---

---

## 8. mock_llm 模块接口

**模块位置**：`src/mock_llm.py`

### generate_analysis(analysis_type, data) -> Dict[str, Any]

**功能**：根据分析类型和数据生成模拟的 AI 分析文本。

**函数签名**：
```python
def generate_analysis(analysis_type: str, data: Dict[str, Any]) -> Dict[str, Any]
```

**参数说明**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| analysis_type | str | 是 | 分析类型，可选值见下表 |
| data | dict | 是 | 分析所需数据 |

**analysis_type 可选值**：

| 值 | 说明 | data 参数内容 |
|----|------|---------------|
| "top_commonality" | Top 内容共性分析 | top_content DataFrame 转换为的字典 |
| "bottom_problem" | Bottom 内容问题分析 | bottom_content DataFrame 转换为的字典 |
| "high_view_low_conv" | 高播放低转化原因分析 | high_views_low_conversion DataFrame 转换为的字典 |
| "low_view_high_conv" | 低播放高转化可复制点 | low_views_high_conversion DataFrame 转换为的字典 |
| "optimization" | 优化建议 | metrics 字典 |

**返回值**：
```python
{
    "success": True,
    "analysis": str,  # 生成的分析文本（1-3句话）
    "message": "分析生成完成"
}
```

**Mock 实现说明**：
- MVP 阶段使用预定义模板 + 数据填充方式
- 不调用真实 LLM API
- 模板根据 analysis_type 选择，数据填充关键指标

---

## 9. utils 模块接口

**模块位置**：`src/utils.py`

### calculate_rate(numerator, denominator) -> float

**功能**：安全计算比率，处理除零情况。

**函数签名**：
```python
def calculate_rate(numerator: float, denominator: float) -> float
```

**参数说明**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| numerator | float | 是 | 分子 |
| denominator | float | 是 | 分母 |

**返回值**：
- 正常情况：`numerator / denominator`
- 除零情况：`0.0`

### format_number(value, format_type) -> str

**功能**：格式化数字用于展示。

**函数签名**：
```python
def format_number(value: float, format_type: str) -> str
```

**参数说明**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| value | float | 是 | 待格式化的数值 |
| format_type | str | 是 | 格式类型，可选值见下表 |

**format_type 可选值**：

| 值 | 说明 | 示例输入 | 示例输出 |
|----|------|----------|----------|
| "int" | 整数格式 | 15000.5 | "15,001" |
| "percent" | 百分比格式 | 0.0523 | "5.23%" |
| "float" | 浮点数格式 | 3.14159 | "3.14" |
| "wan" | 万为单位 | 15000 | "1.5万" |

---

## 修订记录

| 版本 | 日期 | 修订内容 | 修订人 |
|------|------|----------|--------|
| v1.0 | 2026-05-27 | 初始版本 | 产品经理窗口 |
| v1.1 | 2026-05-27 | 统一返回值格式为字典，增加详细字段说明 | 产品经理窗口 |
| v1.2 | 2026-05-27 | 补充除零处理、小数据集行为、别名映射规则、报告下载说明 | 产品经理窗口 |
| v1.3 | 2026-05-27 | 补充 mock_llm 和 utils 模块接口定义，明确 interactions 计算公式 | 产品经理窗口 |
