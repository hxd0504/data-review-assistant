"""
文件上传组件
"""

import streamlit as st
import pandas as pd
from typing import Optional, Tuple


def render_file_uploader() -> Tuple[Optional[object], bool]:
    """
    渲染文件上传组件

    Returns:
        Tuple[Optional[object], bool]: (上传的文件对象或 None, 是否使用示例数据)
    """
    st.subheader("📁 数据上传")

    # 文件上传组件
    uploaded_file = st.file_uploader(
        "上传 CSV 或 Excel 文件",
        type=["csv", "xlsx"],
        help="支持 CSV 和 Excel 格式"
    )

    # 示例数据按钮
    col1, col2 = st.columns([1, 3])
    with col1:
        use_sample = st.button("📋 加载示例数据", help="使用内置示例数据")
    with col2:
        if use_sample:
            st.info("已选择加载示例数据")

    return uploaded_file, use_sample
