# 后端窗口任务清单

依据：`docs/api_contract.md` v1.3、`docs/requirement.md`

---

## Phase 1 — 基础架构

### 任务 1.1：创建 `src/data_processor.py`，实现 `load_data` 和 `validate_columns`

- 函数签名、返回值、异常处理严格按 `api_contract.md` 第 1、2 节
- `validate_columns` 需实现字段别名映射（自动重命名列，冲突优先标准列名）

### 任务 1.2：创建 `src/utils.py`，实现 `calculate_rate` 和 `format_number`

- 按 `api_contract.md` 第 9 节

### 任务 1.3：创建 `data/sample_data.csv`

- 按 `requirement.md` 第 8 节示例数据，至少 5 行

### 任务 1.4：创建 `requirements.txt`

- 至少包含：streamlit, pandas, numpy, openpyxl

---

## Phase 2 — 核心功能

### 任务 2.1：在 `src/data_processor.py` 中实现 `compute_metrics`

- 返回值结构按 `api_contract.md` 第 3 节（summary / averages / medians / extremes / rates / percentiles）
- 除零处理：views=0 时互动率和转化率返回 0.0，使用 `calculate_rate`

### 任务 2.2：在 `src/data_processor.py` 中实现 `identify_cases`

- 筛选逻辑按 `api_contract.md` 第 4 节
- 返回 DataFrame 需包含计算字段：interactions、engagement_rate、conversion_rate

---

## Phase 3 — 报告生成

### 任务 3.1：创建 `src/mock_llm.py`，实现 `generate_analysis`

- 按 `api_contract.md` 第 8 节，使用预定义模板 + 数据填充，不调用真实 LLM

### 任务 3.2：在 `src/data_processor.py` 中实现 `generate_report`

- 参数是 `summary` 和 `cases` 两个 dict，不是 df
- 报告结构按 `api_contract.md` 第 5 节，调用 `mock_llm.generate_analysis` 获取各章节分析文本

---

## 禁止事项

- 不修改 `app.py`、`src/components/`、`tests/`
- 所有接口返回 dict `{"success": bool, ...}`，不抛异常
