"""
数据号效果复盘助手 MVP - Streamlit 主页面
"""

import streamlit as st
from src.data_processor import load_data, validate_columns, compute_metrics, identify_cases, generate_report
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

    # Step 3: 指标计算
    metrics_result = compute_metrics(df)
    if not metrics_result.get("success", False):
        st.error(metrics_result.get("message", "指标计算失败"))
        return

    metrics = metrics_result.get("metrics", {})

    # 展示核心指标
    render_metrics_display(metrics)

    st.markdown("---")

    # Step 4: 案例识别
    cases_result = identify_cases(df)
    if not cases_result.get("success", False):
        st.error(cases_result.get("message", "案例识别失败"))
        return

    # 展示案例表格
    render_cases_tables(cases_result)

    st.markdown("---")

    # Step 5: 报告生成
    report_result = generate_report(
        summary=metrics,
        cases=cases_result.get("cases", {})
    )

    # 展示报告
    render_report_viewer(report_result)


if __name__ == "__main__":
    main()
