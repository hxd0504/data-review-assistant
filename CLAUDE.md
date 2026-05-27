# 数据号效果复盘助手 MVP

Streamlit 单页应用，支持 CSV/Excel 上传、指标计算和 AI 复盘报告。

## 目录结构

- app.py — 前端入口
- src/ — 后端逻辑 (metrics.py, data_loader.py, report_generator.py)
- tests/ — 测试
- data/ — 示例数据
- docs/ — 需求、API 契约、Review、测试报告

## 问题归属

- 页面/上传/展示 → 退回前端窗口
- 指标计算/NaN/除零/Top-Bottom/数据读取/字段校验/CSV兼容 → 退回后端窗口
- 需求不清/验收冲突/字段冲突 → 退回 PM 窗口
- Review 文档问题 → 退回对应 Review 窗口
- 测试报告不完整 → 退回测试窗口
- Git 冲突：主窗口判断来源不直接修。app.py → 前端，src/tests/ → 后端，docs/requirement.md 或 CLAUDE.md → PM

## 合并检查

1. CLAUDE.md、requirement.md、api_contract.md 存在
2. review_backend.md、review_frontend.md、test_report.md 通过
3. pytest 通过，streamlit run app.py 可启动
4. git diff 无越权修改

## 启动

streamlit run app.py
