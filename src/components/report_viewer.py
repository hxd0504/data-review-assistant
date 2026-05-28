"""
报告展示组件
"""

import streamlit as st
from datetime import datetime
from typing import Dict, Any, List


def render_report_viewer(report_result: Dict[str, Any]) -> None:
    """
    渲染复盘报告，使用 st.container + st.expander 分章节折叠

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

    # 解析报告内容并分章节展示
    sections = _parse_report_sections(report)

    # 使用容器展示报告
    expanded_sections = {"数据概览", "异常样本分析", "优化建议", "下一步行动"}
    with st.container():
        for section_title, section_content in sections:
            is_expanded = section_title in expanded_sections
            with st.expander(section_title, expanded=is_expanded):
                st.markdown(section_content)

    # 下载按钮区域
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        # 生成文件名
        date_str = datetime.now().strftime("%Y%m%d")
        filename = f"复盘报告_{date_str}.md"

        st.download_button(
            label="📥 下载完整报告",
            data=report,
            file_name=filename,
            mime="text/markdown",
            help="下载 Markdown 格式的复盘报告",
            use_container_width=True
        )
        st.caption("报告格式：Markdown（.md）")


def _parse_report_sections(report: str) -> List[tuple]:
    """
    解析报告内容，按章节分割

    Args:
        report: Markdown 格式的报告内容

    Returns:
        List[tuple]: (章节标题, 章节内容) 列表
    """
    sections = []
    current_title = ""
    current_content = []

    for line in report.split("\n"):
        # 检测章节标题（## 开头）
        if line.startswith("## "):
            # 保存上一个章节
            if current_title:
                sections.append((current_title, "\n".join(current_content)))

            # 开始新章节
            current_title = line.replace("## ", "").strip()
            current_content = []
        elif line.startswith("# ") and not line.startswith("## "):
            # 主标题跳过，不作为章节
            continue
        else:
            current_content.append(line)

    # 保存最后一个章节
    if current_title:
        sections.append((current_title, "\n".join(current_content)))

    return sections
