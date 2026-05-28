"""
核心指标展示组件
"""

import streamlit as st
from typing import Dict, Any


def render_metrics_display(metrics: Dict[str, Any]) -> None:
    """
    渲染核心指标卡片，带 delta 对比展示

    Args:
        metrics: compute_metrics 返回的 metrics 字典
    """
    st.subheader("📊 核心指标")

    summary = metrics.get("summary", {})
    rates = metrics.get("rates", {})
    averages = metrics.get("averages", {})
    medians = metrics.get("medians", {})
    extremes = metrics.get("extremes", {})

    # 计算 delta 值（与均值对比）
    total_content = summary.get("total_content", 1)
    avg_views = averages.get("avg_views", 0)
    median_views = medians.get("median_views", 0)
    avg_engagement = rates.get("avg_engagement_rate", 0)
    avg_conversion = rates.get("avg_conversion_rate", 0)

    # 第一行：总量指标
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(
            "内容总数",
            f"{summary.get('total_content', 0)} 条"
        )
    with col2:
        st.metric(
            "总播放量",
            f"{summary.get('total_views', 0):,} 次",
            delta=f"均值 {avg_views:,.0f} 次/条",
            delta_color="off"
        )
    with col3:
        st.metric(
            "总互动量",
            f"{summary.get('total_interactions', 0):,} 次"
        )
    with col4:
        st.metric(
            "总转化数",
            f"{summary.get('total_conversions', 0):,} 次"
        )

    st.markdown("")

    # 第二行：平均指标（带 delta）
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(
            "平均播放量",
            f"{avg_views:,.0f} 次",
            delta=f"中位数 {median_views:,.0f} 次",
            delta_color="off"
        )
    with col2:
        # 互动率与基准对比（假设 10% 为基准）
        engagement_delta = avg_engagement - 0.10
        st.metric(
            "平均互动率",
            f"{avg_engagement:.2%}",
            delta=f"{engagement_delta:+.2%} vs 基准",
            delta_color="normal" if engagement_delta >= 0 else "inverse"
        )
    with col3:
        # 转化率与基准对比（假设 5% 为基准）
        conversion_delta = avg_conversion - 0.05
        st.metric(
            "平均转化率",
            f"{avg_conversion:.2%}",
            delta=f"{conversion_delta:+.2%} vs 基准",
            delta_color="normal" if conversion_delta >= 0 else "inverse"
        )
    with col4:
        st.metric(
            "平均互动量",
            f"{averages.get('avg_interactions', 0):,.0f} 次"
        )

    st.markdown("")

    # 第三行：极值指标
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(
            "最高播放量",
            f"{extremes.get('max_views', 0):,} 次"
        )
    with col2:
        st.metric(
            "最低播放量",
            f"{extremes.get('min_views', 0):,} 次"
        )
    with col3:
        max_title = extremes.get('max_views_title', '')
        if max_title:
            display_title = max_title[:12] + "..." if len(max_title) > 12 else max_title
            st.metric("最高播放内容", display_title)
    with col4:
        min_title = extremes.get('min_views_title', '')
        if min_title:
            display_title = min_title[:12] + "..." if len(min_title) > 12 else min_title
            st.metric("最低播放内容", display_title)
