"""
案例展示表格组件
"""

import streamlit as st
import pandas as pd
import altair as alt
from typing import Dict, Any


def render_cases_tables(cases_result: Dict[str, Any]) -> None:
    """
    渲染案例表格，带图表和颜色标记

    Args:
        cases_result: identify_cases 返回的结果字典
    """
    cases = cases_result.get("cases", {})
    case_counts = cases_result.get("case_counts", {})

    # Top 5 内容
    st.subheader("🏆 Top 5 内容")
    top_content = cases.get("top_content", pd.DataFrame())
    if not top_content.empty:
        # 播放量对比图（水平柱状图）
        chart_data = top_content[["title", "views"]].head(5).copy()
        chart_data["title_short"] = chart_data["title"].apply(lambda x: x[:8] + "..." if len(str(x)) > 8 else str(x))

        # 使用 altair 创建水平柱状图
        chart = alt.Chart(chart_data).mark_bar().encode(
            x=alt.X('views:Q', title='播放量'),
            y=alt.Y('title_short:N', title='内容', sort='-x'),
            tooltip=['title', 'views']
        ).properties(
            height=300
        )
        st.altair_chart(chart, use_container_width=True)

        # 数据表格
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

    st.markdown("---")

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

    st.markdown("---")

    # 高播放低转化内容（带颜色标记）
    st.subheader("⚠️ 高播放低转化内容")
    high_view_low_conv = cases.get("high_views_low_conversion", pd.DataFrame())
    if not high_view_low_conv.empty:
        st.warning(f"发现 {len(high_view_low_conv)} 条高播放低转化内容，需要优化转化路径")

        # 使用带样式的表格
        styled_df = high_view_low_conv[["title", "views", "engagement_rate", "conversion_rate"]].copy()
        styled_df.columns = ["标题", "播放量", "互动率", "转化率"]

        # 高亮显示低转化率
        def highlight_low_conversion(row):
            styles = [''] * len(row)
            if row.name < len(high_view_low_conv):
                conv_rate = high_view_low_conv.iloc[row.name]["conversion_rate"]
                if conv_rate < 0.02:  # 转化率低于2%标红
                    styles[3] = 'color: red; font-weight: bold'
                elif conv_rate < 0.05:  # 转化率低于5%标橙
                    styles[3] = 'color: orange'
            return styles

        st.dataframe(
            styled_df,
            use_container_width=True
        )
        st.caption(f"共 {case_counts.get('high_views_low_conversion_count', 0)} 条内容")
    else:
        st.success("暂无高播放低转化内容")

    st.markdown("---")

    # 低播放高转化内容（带颜色标记）
    st.subheader("💎 低播放高转化内容")
    low_view_high_conv = cases.get("low_views_high_conversion", pd.DataFrame())
    if not low_view_high_conv.empty:
        st.success(f"发现 {len(low_view_high_conv)} 条低播放高转化内容，值得增加投放")

        styled_df = low_view_high_conv[["title", "views", "engagement_rate", "conversion_rate"]].copy()
        styled_df.columns = ["标题", "播放量", "互动率", "转化率"]

        st.dataframe(
            styled_df,
            use_container_width=True
        )
        st.caption(f"共 {case_counts.get('low_views_high_conversion_count', 0)} 条内容")
    else:
        st.info("暂无低播放高转化内容")
