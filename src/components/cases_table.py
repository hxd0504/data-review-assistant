"""
案例展示表格组件
"""

import streamlit as st
import pandas as pd
from typing import Dict, Any


def render_cases_tables(cases_result: Dict[str, Any]) -> None:
    """
    渲染案例表格

    Args:
        cases_result: identify_cases 返回的结果字典
    """
    cases = cases_result.get("cases", {})
    case_counts = cases_result.get("case_counts", {})

    # Top 5 内容
    st.subheader("🏆 Top 5 内容")
    top_content = cases.get("top_content", pd.DataFrame())
    if not top_content.empty:
        st.dataframe(
            top_content[["title", "views", "engagement_rate", "conversion_rate"]],
            use_container_width=True,
            column_config={
                "title": "标题",
                "views": st.column_config.NumberColumn("播放量", format="%d"),
                "engagement_rate": st.column_config.NumberColumn("互动率", format="%.2%"),
                "conversion_rate": st.column_config.NumberColumn("转化率", format="%.2%"),
            }
        )
        st.caption(f"共 {case_counts.get('top_count', 0)} 条内容")
    else:
        st.info("暂无 Top 内容数据")

    # Bottom 5 内容
    st.subheader("📉 Bottom 5 内容")
    bottom_content = cases.get("bottom_content", pd.DataFrame())
    if not bottom_content.empty:
        st.dataframe(
            bottom_content[["title", "views", "engagement_rate", "conversion_rate"]],
            use_container_width=True,
            column_config={
                "title": "标题",
                "views": st.column_config.NumberColumn("播放量", format="%d"),
                "engagement_rate": st.column_config.NumberColumn("互动率", format="%.2%"),
                "conversion_rate": st.column_config.NumberColumn("转化率", format="%.2%"),
            }
        )
        st.caption(f"共 {case_counts.get('bottom_count', 0)} 条内容")
    else:
        st.info("暂无 Bottom 内容数据")

    # 高播放低转化内容
    st.subheader("⚠️ 高播放低转化内容")
    high_view_low_conv = cases.get("high_views_low_conversion", pd.DataFrame())
    if not high_view_low_conv.empty:
        st.dataframe(
            high_view_low_conv[["title", "views", "engagement_rate", "conversion_rate"]],
            use_container_width=True,
            column_config={
                "title": "标题",
                "views": st.column_config.NumberColumn("播放量", format="%d"),
                "engagement_rate": st.column_config.NumberColumn("互动率", format="%.2%"),
                "conversion_rate": st.column_config.NumberColumn("转化率", format="%.2%"),
            }
        )
        st.caption(f"共 {case_counts.get('high_views_low_conversion_count', 0)} 条内容")
    else:
        st.info("暂无高播放低转化内容")

    # 低播放高转化内容
    st.subheader("💎 低播放高转化内容")
    low_view_high_conv = cases.get("low_views_high_conversion", pd.DataFrame())
    if not low_view_high_conv.empty:
        st.dataframe(
            low_view_high_conv[["title", "views", "engagement_rate", "conversion_rate"]],
            use_container_width=True,
            column_config={
                "title": "标题",
                "views": st.column_config.NumberColumn("播放量", format="%d"),
                "engagement_rate": st.column_config.NumberColumn("互动率", format="%.2%"),
                "conversion_rate": st.column_config.NumberColumn("转化率", format="%.2%"),
            }
        )
        st.caption(f"共 {case_counts.get('low_views_high_conversion_count', 0)} 条内容")
    else:
        st.info("暂无低播放高转化内容")
