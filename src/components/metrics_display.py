"""
核心指标展示组件
"""

import streamlit as st
from typing import Dict, Any


def render_metrics_display(metrics: Dict[str, Any]) -> None:
    """
    渲染核心指标卡片

    Args:
        metrics: compute_metrics 返回的 metrics 字典
    """
    st.subheader("📊 核心指标")

    summary = metrics.get("summary", {})
    rates = metrics.get("rates", {})
    averages = metrics.get("averages", {})

    # 第一行：总量指标
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("内容总数", f"{summary.get('total_content', 0)} 条")
    with col2:
        st.metric("总播放量", f"{summary.get('total_views', 0):,} 次")
    with col3:
        st.metric("总互动量", f"{summary.get('total_interactions', 0):,} 次")
    with col4:
        st.metric("总转化数", f"{summary.get('total_conversions', 0):,} 次")

    # 第二行：平均指标
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("平均播放量", f"{averages.get('avg_views', 0):,.0f} 次")
    with col2:
        st.metric("平均互动率", f"{rates.get('avg_engagement_rate', 0):.2%}")
    with col3:
        st.metric("平均转化率", f"{rates.get('avg_conversion_rate', 0):.2%}")
    with col4:
        st.metric("平均互动量", f"{averages.get('avg_interactions', 0):,.0f} 次")

    # 第三行：极值指标
    extremes = metrics.get("extremes", {})
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("最高播放量", f"{extremes.get('max_views', 0):,} 次")
    with col2:
        st.metric("最低播放量", f"{extremes.get('min_views', 0):,} 次")
    with col3:
        max_title = extremes.get('max_views_title', '')
        if max_title:
            st.metric("最高播放内容", max_title[:10] + "..." if len(max_title) > 10 else max_title)
    with col4:
        min_title = extremes.get('min_views_title', '')
        if min_title:
            st.metric("最低播放内容", min_title[:10] + "..." if len(min_title) > 10 else min_title)
