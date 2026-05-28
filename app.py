"""
数据号效果复盘助手 MVP - Streamlit 主页面
"""

import streamlit as st
import pandas as pd
from src.data_processor import load_data, validate_columns
from src.metrics import compute_metrics, identify_cases
from src.report_generator import generate_report
from src.components import (
    render_file_uploader,
    render_metrics_display,
    render_cases_tables,
    render_report_viewer,
)


def main():
    """主函数"""
    # 页面配置
    st.set_page_config(
        page_title="数据号效果复盘助手 MVP",
        page_icon="📊",
        layout="wide"
    )

    # 页面标题
    st.title("📊 数据号效果复盘助手 MVP")
    st.markdown("---")

    # 项目说明
    with st.expander("📋 项目说明", expanded=False):
        st.markdown("""
        **数据号效果复盘助手 MVP** 是一个基于 Streamlit 的数据分析工具，用于帮助用户快速分析内容数据并生成复盘报告。

        **主要功能：**
        - 支持上传 CSV/Excel 数据文件
        - 自动计算核心指标（播放量、互动率、转化率等）
        - 识别 Top/Bottom 内容和特殊案例
        - 生成 AI 复盘报告

        **使用方法：**
        1. 上传数据文件或点击"加载示例数据"
        2. 系统自动分析数据并展示结果
        3. 查看 AI 生成的复盘报告
        """)

    # 文件上传组件
    uploaded_file, use_sample = render_file_uploader()

    # 确定数据来源
    df = None
    if uploaded_file is not None:
        # 使用上传的文件
        load_result = load_data(uploaded_file)
    elif use_sample:
        # 使用示例数据
        load_result = load_data("data/sample_data.csv")
    else:
        # 默认使用示例数据
        load_result = load_data("data/sample_data.csv")

    # 检查加载结果
    if not load_result.get("success", False):
        st.error(load_result.get("message", "数据加载失败"))
        return

    df = load_result.get("data")
    if df is None:
        st.error("数据加载失败：返回数据为空")
        return

    st.success(f"✅ 数据加载成功，共 {load_result.get('rows', len(df))} 条记录")

    # 数据预览
    st.subheader("👀 数据预览")
    st.dataframe(df.head(10), use_container_width=True)

    st.markdown("---")

    # 字段校验
    validate_result = validate_columns(df)
    if not validate_result.get("success", False):
        st.error(validate_result.get("message", "字段校验失败"))
        return

    df = validate_result.get("df", df)
    st.success(validate_result.get("message", "字段校验通过"))

    # 提示缺失的可选字段
    missing_optional = validate_result.get("missing_optional", [])
    if missing_optional:
        st.warning(f"以下可选字段缺失，部分功能可能受限：{', '.join(missing_optional)}")

    st.markdown("---")

    # 指标计算
    try:
        df_with_metrics = compute_metrics(df)
    except Exception as e:
        st.error(f"❌ 指标计算失败：{str(e)}")
        return

    # 计算汇总指标
    total_content = len(df_with_metrics)
    total_views = int(df_with_metrics['views'].sum())
    total_cost = float(df_with_metrics['cost'].sum()) if 'cost' in df_with_metrics.columns else 0
    total_conversions = int(df_with_metrics['conversions'].sum())

    # 计算互动量
    df_with_metrics['interactions'] = df_with_metrics['likes'] + df_with_metrics['comments'] + df_with_metrics['shares']
    total_interactions = int(df_with_metrics['interactions'].sum())

    # 计算平均指标
    avg_engagement_rate = df_with_metrics['engagement_rate'].mean()
    avg_click_rate = df_with_metrics['click_rate'].mean() if 'click_rate' in df_with_metrics.columns else 0
    avg_conversion_rate = df_with_metrics['conversion_rate'].mean()

    # 极值
    max_views = int(df_with_metrics['views'].max())
    min_views = int(df_with_metrics['views'].min())
    max_views_title = df_with_metrics.loc[df_with_metrics['views'].idxmax(), 'title'] if total_content > 0 else ""
    min_views_title = df_with_metrics.loc[df_with_metrics['views'].idxmin(), 'title'] if total_content > 0 else ""

    # 构建 metrics 字典
    metrics = {
        "summary": {
            "total_content": total_content,
            "date_range": ("", ""),
            "total_views": total_views,
            "total_likes": int(df_with_metrics['likes'].sum()),
            "total_comments": int(df_with_metrics['comments'].sum()),
            "total_shares": int(df_with_metrics['shares'].sum()),
            "total_conversions": total_conversions,
            "total_interactions": total_interactions,
        },
        "averages": {
            "avg_views": float(df_with_metrics['views'].mean()),
            "avg_likes": float(df_with_metrics['likes'].mean()),
            "avg_comments": float(df_with_metrics['comments'].mean()),
            "avg_shares": float(df_with_metrics['shares'].mean()),
            "avg_conversions": float(df_with_metrics['conversions'].mean()),
            "avg_interactions": float(df_with_metrics['interactions'].mean()),
        },
        "medians": {
            "median_views": float(df_with_metrics['views'].median()),
            "median_likes": float(df_with_metrics['likes'].median()),
            "median_comments": float(df_with_metrics['comments'].median()),
            "median_shares": float(df_with_metrics['shares'].median()),
            "median_conversions": float(df_with_metrics['conversions'].median()),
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
            "views_p25": float(df_with_metrics['views'].quantile(0.25)),
            "views_p75": float(df_with_metrics['views'].quantile(0.75)),
            "conversion_rate_p25": float(df_with_metrics['conversion_rate'].quantile(0.25)),
            "conversion_rate_p75": float(df_with_metrics['conversion_rate'].quantile(0.75)),
        }
    }

    # 展示核心指标
    render_metrics_display(metrics)

    st.markdown("---")

    # 案例识别
    try:
        cases_result = identify_cases(df_with_metrics)
    except Exception as e:
        st.error(f"❌ 案例识别失败：{str(e)}")
        return

    # 展示案例表格
    render_cases_tables(cases_result)

    st.markdown("---")

    # 报告生成
    try:
        # 将 cases_result 转换为 generate_report 需要的格式
        cases = cases_result.get("cases", {})
        report_result = generate_report(summary=metrics, cases=cases)
    except Exception as e:
        st.error(f"❌ 报告生成失败：{str(e)}")
        return

    # 展示报告
    render_report_viewer(report_result)


if __name__ == "__main__":
    main()
