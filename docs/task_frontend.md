# 前端窗口任务清单

依据：`docs/api_contract.md` v1.3、`docs/requirement.md`、`CLAUDE.md`

---

## Phase 1 — 基础架构

### 任务 1.1：创建 `app.py`，实现基础页面框架

- 页面标题：`数据号效果复盘助手 MVP`
- 文件上传组件（`st.file_uploader`），支持 CSV 和 Excel
- 无上传时提供"加载示例数据"按钮，默认读取 `data/sample_data.csv`
- 按 `api_contract.md` 第 6 节的完整调用流程串联后端接口

### 任务 1.2：创建 `src/components/__init__.py`

---

## Phase 2 — 核心功能

### 任务 2.1：创建 `src/components/metrics_display.py`

- 展示核心指标卡片（使用 `st.metric` 或 `st.columns`）
- 展示指标：总播放量、平均互动率、平均转化率、内容数量等

### 任务 2.2：创建 `src/components/cases_table.py`

- 展示 Top 5 内容表
- 展示 Bottom 5 内容表
- 展示高播放低转化内容表
- 展示低播放高转化内容表
- 使用 `st.dataframe` 或 `st.table`

---

## Phase 3 — 报告展示

### 任务 3.1：创建 `src/components/report_viewer.py`

- 使用 `st.markdown` 展示报告
- 使用 `st.download_button` 实现下载（文件名：`复盘报告_{日期}.md`）

### 任务 3.2：创建 `src/components/file_uploader.py`

- 如果上传逻辑复杂可从 app.py 中抽离

---

## 错误处理

- 每个后端接口调用后检查 `success` 字段
- 失败时用 `st.error(result["message"])` 展示
- 数据为空时页面不崩溃

---

## 禁止事项

- 不修改 `src/data_processor.py`、`src/mock_llm.py`、`tests/`
- 不写指标计算逻辑，全部调用后端接口
