"""
数据处理模块 - 核心业务逻辑
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Union, Dict, Any, List, Tuple
from .utils import calculate_rate

# 必填字段列表
REQUIRED_COLUMNS = ["title", "publish_date", "views", "likes", "comments", "shares", "conversions"]

# 可选字段列表
OPTIONAL_COLUMNS = ["content_type", "category", "tags", "platform", "cost"]

# 字段别名映射
FIELD_ALIASES = {
    "views": ["播放量", "阅读量", "浏览量", "view_count", "pv"],
    "likes": ["点赞数", "点赞", "like_count"],
    "comments": ["评论数", "评论", "comment_count"],
    "shares": ["分享数", "转发数", "share_count"],
    "conversions": ["转化数", "转化", "conversion_count", "订单数"],
    "title": ["标题", "内容标题", "content_title"],
    "publish_date": ["发布日期", "日期", "date", "created_at"],
}


def load_data(file_or_path: Union[str, Path, Any]) -> Dict[str, Any]:
    """
    加载 CSV 或 Excel 文件，返回 DataFrame。
    """
    try:
        # 处理 Streamlit UploadedFile 对象
        if hasattr(file_or_path, 'read'):
            filename = getattr(file_or_path, 'name', '')
            if filename.endswith('.csv'):
                df = pd.read_csv(file_or_path)
            elif filename.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(file_or_path)
            else:
                return {"success": False, "data": None, "message": "不支持的文件格式，请上传 CSV 或 Excel 文件"}
        else:
            path = Path(file_or_path)
            if not path.exists():
                return {"success": False, "data": None, "message": f"文件不存在：{path}"}

            suffix = path.suffix.lower()
            if suffix == '.csv':
                df = pd.read_csv(path)
            elif suffix in ('.xlsx', '.xls'):
                df = pd.read_excel(path)
            else:
                return {"success": False, "data": None, "message": "不支持的文件格式，请上传 CSV 或 Excel 文件"}

        if df.empty:
            return {"success": False, "data": None, "message": "文件为空，没有数据"}

        return {
            "success": True,
            "data": df,
            "rows": len(df),
            "columns": len(df.columns),
            "message": "数据加载成功"
        }

    except Exception as e:
        return {"success": False, "data": None, "message": f"文件解析失败：{str(e)}"}


def validate_columns(df: pd.DataFrame) -> Dict[str, Any]:
    """
    校验 DataFrame 是否包含必填字段，自动进行字段别名映射。
    """
    df = df.copy()
    column_mapping = {}

    # 别名映射（不区分大小写，去除空格）
    df.columns = [col.strip() for col in df.columns]

    for standard_name, aliases in FIELD_ALIASES.items():
        if standard_name in df.columns:
            continue

        for alias in aliases:
            matched_cols = [col for col in df.columns if col.lower() == alias.lower()]
            if matched_cols:
                original_col = matched_cols[0]
                df = df.rename(columns={original_col: standard_name})
                column_mapping[original_col] = standard_name
                break

    missing_required = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing_required:
        return {
            "success": False,
            "df": None,
            "missing_required": missing_required,
            "message": f"缺少必填字段：{', '.join(missing_required)}"
        }

    missing_optional = [col for col in OPTIONAL_COLUMNS if col not in df.columns]

    message = "字段校验通过"
    if column_mapping:
        mapping_info = ", ".join([f"{k} -> {v}" for k, v in column_mapping.items()])
        message += f"（已自动映射：{mapping_info}）"

    return {
        "success": True,
        "df": df,
        "column_mapping": column_mapping,
        "missing_optional": missing_optional,
        "message": message
    }


def compute_metrics(df: pd.DataFrame) -> Dict[str, Any]:
    """
    计算核心指标汇总。
    """
    try:
        # 确保数值列是数值类型
        numeric_cols = ["views", "likes", "comments", "shares", "conversions"]
        for col in numeric_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

        # 计算互动量
        df["interactions"] = df["likes"] + df["comments"] + df["shares"]

        # 计算互动率和转化率
        df["engagement_rate"] = df.apply(
            lambda row: calculate_rate(row["interactions"], row["views"]), axis=1
        )
        df["conversion_rate"] = df.apply(
            lambda row: calculate_rate(row["conversions"], row["views"]), axis=1
        )

        # 汇总指标
        total_views = int(df["views"].sum())
        total_likes = int(df["likes"].sum())
        total_comments = int(df["comments"].sum())
        total_shares = int(df["shares"].sum())
        total_conversions = int(df["conversions"].sum())
        total_interactions = int(df["interactions"].sum())

        # 日期范围
        if "publish_date" in df.columns:
            try:
                dates = pd.to_datetime(df["publish_date"])
                date_range = (str(dates.min().date()), str(dates.max().date()))
            except:
                date_range = ("", "")
        else:
            date_range = ("", "")

        # 均值
        avg_views = float(df["views"].mean())
        avg_likes = float(df["likes"].mean())
        avg_comments = float(df["comments"].mean())
        avg_shares = float(df["shares"].mean())
        avg_conversions = float(df["conversions"].mean())
        avg_interactions = float(df["interactions"].mean())

        # 中位数
        median_views = float(df["views"].median())
        median_likes = float(df["likes"].median())
        median_comments = float(df["comments"].median())
        median_shares = float(df["shares"].median())
        median_conversions = float(df["conversions"].median())

        # 极值
        max_views = int(df["views"].max())
        min_views = int(df["views"].min())
        max_views_idx = df["views"].idxmax()
        min_views_idx = df["views"].idxmin()
        max_views_title = str(df.loc[max_views_idx, "title"]) if "title" in df.columns else ""
        min_views_title = str(df.loc[min_views_idx, "title"]) if "title" in df.columns else ""

        # 比率
        avg_engagement_rate = float(df["engagement_rate"].mean())
        avg_conversion_rate = float(df["conversion_rate"].mean())

        # 分位数
        views_p25 = float(df["views"].quantile(0.25))
        views_p75 = float(df["views"].quantile(0.75))
        conversion_rate_p25 = float(df["conversion_rate"].quantile(0.25))
        conversion_rate_p75 = float(df["conversion_rate"].quantile(0.75))

        metrics = {
            "summary": {
                "total_content": len(df),
                "date_range": date_range,
                "total_views": total_views,
                "total_likes": total_likes,
                "total_comments": total_comments,
                "total_shares": total_shares,
                "total_conversions": total_conversions,
                "total_interactions": total_interactions,
            },
            "averages": {
                "avg_views": avg_views,
                "avg_likes": avg_likes,
                "avg_comments": avg_comments,
                "avg_shares": avg_shares,
                "avg_conversions": avg_conversions,
                "avg_interactions": avg_interactions,
            },
            "medians": {
                "median_views": median_views,
                "median_likes": median_likes,
                "median_comments": median_comments,
                "median_shares": median_shares,
                "median_conversions": median_conversions,
            },
            "extremes": {
                "max_views": max_views,
                "min_views": min_views,
                "max_views_title": max_views_title,
                "min_views_title": min_views_title,
            },
            "rates": {
                "avg_engagement_rate": avg_engagement_rate,
                "avg_conversion_rate": avg_conversion_rate,
            },
            "percentiles": {
                "views_p25": views_p25,
                "views_p75": views_p75,
                "conversion_rate_p25": conversion_rate_p25,
                "conversion_rate_p75": conversion_rate_p75,
            }
        }

        return {"success": True, "metrics": metrics, "message": "指标计算完成"}

    except Exception as e:
        return {"success": False, "metrics": None, "message": f"指标计算失败：{str(e)}"}


def identify_cases(df: pd.DataFrame, top_n: int = 5, bottom_n: int = 5) -> Dict[str, Any]:
    """
    识别 Top/Bottom 内容和异常样本。
    """
    try:
        df = df.copy()

        # 确保数值列是数值类型
        numeric_cols = ["views", "likes", "comments", "shares", "conversions"]
        for col in numeric_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

        # 计算互动量和率
        df["interactions"] = df["likes"] + df["comments"] + df["shares"]
        df["engagement_rate"] = df.apply(
            lambda row: calculate_rate(row["interactions"], row["views"]), axis=1
        )
        df["conversion_rate"] = df.apply(
            lambda row: calculate_rate(row["conversions"], row["views"]), axis=1
        )

        # 计算分位数
        views_p25 = df["views"].quantile(0.25)
        views_p75 = df["views"].quantile(0.75)
        conversion_rate_p25 = df["conversion_rate"].quantile(0.25)
        conversion_rate_p75 = df["conversion_rate"].quantile(0.75)

        # 输出列
        output_cols = ["title", "publish_date", "views", "likes", "comments", "shares",
                       "conversions", "interactions", "engagement_rate", "conversion_rate"]
        output_cols = [col for col in output_cols if col in df.columns]

        # Top 内容：按 views 降序
        top_content = df.nlargest(top_n, "views")[output_cols].reset_index(drop=True)

        # Bottom 内容：按 views 升序
        bottom_content = df.nsmallest(bottom_n, "views")[output_cols].reset_index(drop=True)

        # 高播放低转化：views > P75 且 conversion_rate < P25
        high_views_low_conv = df[
            (df["views"] > views_p75) & (df["conversion_rate"] < conversion_rate_p25)
        ][output_cols].reset_index(drop=True)

        # 低播放高转化：views < P25 且 conversion_rate > P75
        low_views_high_conv = df[
            (df["views"] < views_p25) & (df["conversion_rate"] > conversion_rate_p75)
        ][output_cols].reset_index(drop=True)

        cases = {
            "top_content": top_content,
            "bottom_content": bottom_content,
            "high_views_low_conversion": high_views_low_conv,
            "low_views_high_conversion": low_views_high_conv,
        }

        case_counts = {
            "top_count": len(top_content),
            "bottom_count": len(bottom_content),
            "high_views_low_conversion_count": len(high_views_low_conv),
            "low_views_high_conversion_count": len(low_views_high_conv),
        }

        thresholds = {
            "views_p25": views_p25,
            "views_p75": views_p75,
            "conversion_rate_p25": conversion_rate_p25,
            "conversion_rate_p75": conversion_rate_p75,
        }

        return {
            "success": True,
            "cases": cases,
            "case_counts": case_counts,
            "thresholds": thresholds,
            "message": "案例识别完成"
        }

    except Exception as e:
        return {"success": False, "cases": None, "message": f"案例识别失败：{str(e)}"}


def generate_report(summary: Dict[str, Any], cases: Dict[str, Any]) -> Dict[str, Any]:
    """
    根据指标汇总和案例数据，生成固定结构的 Markdown 复盘报告。
    """
    try:
        from .mock_llm import generate_analysis

        sections = []

        # 一、数据概览
        overview_section = _generate_overview_section(summary)
        sections.append(("一、数据概览", overview_section))

        # 二、Top 内容分析
        top_section = _generate_top_section(cases)
        sections.append(("二、Top 内容分析", top_section))

        # 三、Bottom 内容分析
        bottom_section = _generate_bottom_section(cases)
        sections.append(("三、Bottom 内容分析", bottom_section))

        # 四、异常样本分析
        anomaly_section = _generate_anomaly_section(cases)
        sections.append(("四、异常样本分析", anomaly_section))

        # 五、优化建议
        optimization_result = generate_analysis("optimization", summary)
        optimization_text = optimization_result.get("analysis", "") if optimization_result.get("success") else ""
        suggestion_section = f"## 五、优化建议\n\n{optimization_text}"
        sections.append(("五、优化建议", suggestion_section))

        # 六、下一步行动
        action_section = _generate_action_section(summary, cases)
        sections.append(("六、下一步行动", action_section))

        # 组装报告
        report = "# 数据号效果复盘报告\n\n"
        report += "\n\n".join([section[1] for section in sections])

        report_sections = [section[0] for section in sections]

        return {
            "success": True,
            "report": report,
            "report_sections": report_sections,
            "message": "报告生成完成"
        }

    except Exception as e:
        return {"success": False, "report": None, "message": f"报告生成失败：{str(e)}"}


def _generate_overview_section(summary: Dict[str, Any]) -> str:
    """生成数据概览部分"""
    s = summary.get("summary", {})
    rates = summary.get("rates", {})
    date_range = s.get("date_range", ("", ""))

    return f"""## 一、数据概览

- **分析周期**：{date_range[0]} 至 {date_range[1]}
- **内容数量**：{s.get('total_content', 0)} 篇
- **总播放量**：{s.get('total_views', 0):,}
- **平均互动率**：{rates.get('avg_engagement_rate', 0):.2%}
- **平均转化率**：{rates.get('avg_conversion_rate', 0):.2%}"""


def _generate_top_section(cases: Dict[str, Any]) -> str:
    """生成 Top 内容分析部分"""
    from .mock_llm import generate_analysis

    top_content = cases.get("top_content")
    if top_content is None or (hasattr(top_content, 'empty') and top_content.empty):
        return "## 二、Top 内容分析\n\n暂无数据"

    # 生成表格
    table = "| 排名 | 标题 | 播放量 | 互动率 | 转化率 |\n"
    table += "|------|------|--------|--------|--------|\n"
    for i, (_, row) in enumerate(top_content.iterrows(), 1):
        title = str(row.get("title", ""))[:20]
        if len(str(row.get("title", ""))) > 20:
            title += "..."
        table += f"| {i} | {title} | {row.get('views', 0):,} | {row.get('engagement_rate', 0):.2%} | {row.get('conversion_rate', 0):.2%} |\n"

    # 获取共性分析
    analysis_result = generate_analysis("top_commonality", top_content.to_dict() if hasattr(top_content, 'to_dict') else {})
    analysis_text = analysis_result.get("analysis", "") if analysis_result.get("success") else ""

    return f"""## 二、Top 内容分析

{table}

**共性特征**：{analysis_text}"""


def _generate_bottom_section(cases: Dict[str, Any]) -> str:
    """生成 Bottom 内容分析部分"""
    from .mock_llm import generate_analysis

    bottom_content = cases.get("bottom_content")
    if bottom_content is None or (hasattr(bottom_content, 'empty') and bottom_content.empty):
        return "## 三、Bottom 内容分析\n\n暂无数据"

    # 生成表格
    table = "| 排名 | 标题 | 播放量 | 互动率 | 转化率 |\n"
    table += "|------|------|--------|--------|--------|\n"
    for i, (_, row) in enumerate(bottom_content.iterrows(), 1):
        title = str(row.get("title", ""))[:20]
        if len(str(row.get("title", ""))) > 20:
            title += "..."
        table += f"| {i} | {title} | {row.get('views', 0):,} | {row.get('engagement_rate', 0):.2%} | {row.get('conversion_rate', 0):.2%} |\n"

    # 获取问题分析
    analysis_result = generate_analysis("bottom_problem", bottom_content.to_dict() if hasattr(bottom_content, 'to_dict') else {})
    analysis_text = analysis_result.get("analysis", "") if analysis_result.get("success") else ""

    return f"""## 三、Bottom 内容分析

{table}

**问题分析**：{analysis_text}"""


def _generate_anomaly_section(cases: Dict[str, Any]) -> str:
    """生成异常样本分析部分"""
    from .mock_llm import generate_analysis

    sections = ["## 四、异常样本分析\n"]

    # 高播放低转化
    high_low = cases.get("high_views_low_conversion")
    if high_low is not None and not (hasattr(high_low, 'empty') and high_low.empty):
        table = "| 标题 | 播放量 | 转化率 |\n"
        table += "|------|--------|--------|\n"
        for _, row in high_low.iterrows():
            title = str(row.get("title", ""))[:20]
            if len(str(row.get("title", ""))) > 20:
                title += "..."
            table += f"| {title} | {row.get('views', 0):,} | {row.get('conversion_rate', 0):.2%} |\n"

        analysis_result = generate_analysis("high_view_low_conv", high_low.to_dict() if hasattr(high_low, 'to_dict') else {})
        analysis_text = analysis_result.get("analysis", "") if analysis_result.get("success") else ""

        sections.append(f"### 4.1 高播放低转化\n\n{table}\n**可能原因**：{analysis_text}")
    else:
        sections.append("### 4.1 高播放低转化\n\n暂无符合条件的数据")

    # 低播放高转化
    low_high = cases.get("low_views_high_conversion")
    if low_high is not None and not (hasattr(low_high, 'empty') and low_high.empty):
        table = "| 标题 | 播放量 | 转化率 |\n"
        table += "|------|--------|--------|\n"
        for _, row in low_high.iterrows():
            title = str(row.get("title", ""))[:20]
            if len(str(row.get("title", ""))) > 20:
                title += "..."
            table += f"| {title} | {row.get('views', 0):,} | {row.get('conversion_rate', 0):.2%} |\n"

        analysis_result = generate_analysis("low_view_high_conv", low_high.to_dict() if hasattr(low_high, 'to_dict') else {})
        analysis_text = analysis_result.get("analysis", "") if analysis_result.get("success") else ""

        sections.append(f"### 4.2 低播放高转化\n\n{table}\n**可复制点**：{analysis_text}")
    else:
        sections.append("### 4.2 低播放高转化\n\n暂无符合条件的数据")

    return "\n\n".join(sections)


def _generate_action_section(summary: Dict[str, Any], cases: Dict[str, Any]) -> str:
    """生成下一步行动部分"""
    rates = summary.get("rates", {})
    avg_engagement = rates.get("avg_engagement_rate", 0)
    avg_conversion = rates.get("avg_conversion_rate", 0)

    actions = []

    if avg_engagement < 0.1:
        actions.append("- [ ] 优化内容开头，提升互动率")
    if avg_conversion < 0.1:
        actions.append("- [ ] 优化转化路径，提升转化率")

    actions.append("- [ ] 复制 Top 内容的成功要素")
    actions.append("- [ ] 分析 Bottom 内容的改进空间")
    actions.append("- [ ] 测试高播放低转化内容的优化方案")
    actions.append("- [ ] 放量低播放高转化内容")

    actions_text = "\n".join(actions)

    return f"""## 六、下一步行动

{actions_text}"""
