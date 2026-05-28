"""
报告展示组件
"""

import streamlit as st
from datetime import datetime
from typing import Dict, Any


def render_report_viewer(report_result: Dict[str, Any]) -> None:
    """
    渲染复盘报告

    Args:
        report_result: generate_report 返回的结果字典
    """
    st.subheader("📝 AI 复盘报告")

    if not report_result.get("success", False):
        st.error(report_result.get("message", "报告生成失败"))
        return

    report = report_result.get("report", "")
    report_sections = report_result.get("report_sections", [])

    if not report:
        st.warning("报告内容为空")
        return

    # 展示报告
    st.markdown(report)

    # 下载按钮
    st.markdown("---")
    col1, col2 = st.columns([1, 3])
    with col1:
        # 生成文件名
        date_str = datetime.now().strftime("%Y%m%d")
        filename = f"复盘报告_{date_str}.md"

        st.download_button(
            label="📥 下载报告",
            data=report,
            file_name=filename,
            mime="text/markdown",
            help="下载 Markdown 格式的复盘报告"
        )
    with col2:
        st.caption("报告格式：Markdown（.md）")
