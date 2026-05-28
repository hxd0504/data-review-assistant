# 问题与解决方案记录

本文档记录项目开发过程中遇到的问题、解决方案和重要决策。

---

## [2026-05-27] 多窗口协作规则制定

**问题描述**：
本项目采用多窗口协作模式（产品经理、后端、前端、Review、测试、主窗口），需要明确各窗口的职责边界和协作规则，避免越权修改和职责不清。

**影响范围**：
- 所有开发窗口
- 代码审查流程
- 测试验收流程
- 合并发布流程

**解决方案**：
1. 在 CLAUDE.md 中明确各角色职责和文件所有权
2. 制定禁止越权规则，任何报错必须退回对应窗口修改
3. 建立标准开发流程：需求 -> 任务分配 -> 并行开发 -> Review -> 测试 -> 合并
4. 定义 Git 分支规则和提交规范
5. 建立问题记录机制，所有问题和解决方案记录在本文件

**责任窗口**：产品经理窗口

**状态**：已解决

**相关文档**：
- `CLAUDE.md` - 项目协作规范
- `docs/requirement.md` - 需求文档
- `docs/api_contract.md` - API 接口契约

---

## [2026-05-27] 主控窗口审查反馈修正

**问题描述**：
主控窗口审查 PM 文档发现 9 个问题：
- 严重问题 3 个：字段定义冲突、文件名冲突、返回值矛盾
- 中等问题 3 个：除零场景未定义、小数据集阈值行为未定义、别名映射边界模糊
- 轻微问题 3 个：报告下载定义模糊、示例数据文件名不一致、日期占位符

**影响范围**：
- `docs/api_contract.md` - 接口契约
- `docs/requirement.md` - 需求文档
- `CLAUDE.md` - 协作规范
- `PROBLEMS-AND-SOLUTIONS.md` - 问题记录

**解决方案**：
1. 统一字段体系为：title, publish_date, views, likes, comments, shares, conversions
2. 统一文件结构为：`src/data_processor.py`（单一模块）
3. 统一返回值格式为字典 `{"success": bool, ...}`，不抛异常
4. 补充除零处理：views=0 时互动率和转化率返回 0.0
5. 补充小数据集行为：P25/P75 使用 pandas 线性插值，空结果返回空 DataFrame
6. 明确别名映射规则：自动重命名列，冲突时优先使用标准列名
7. 补充报告下载说明：前端实现，不涉及后端接口
8. 统一示例数据文件名：`sample_data.csv`
9. 将所有日期占位符改为实际日期：2026-05-27

**责任窗口**：产品经理窗口

**状态**：已解决

**相关文档**：
- `docs/api_contract.md` - 已更新至 v1.2
- `docs/requirement.md` - 已更新至 v1.0
- `CLAUDE.md` - 已更新至 v1.1
- `PROBLEMS-AND-SOLUTIONS.md` - 已更新

---

## [2026-05-27] 主控窗口二次审查反馈修正

**问题描述**：
主控窗口二次审查发现 4 个新问题：
- 问题A：CLAUDE.md 暗示 generate_report 参数风格与其他函数一致，实际不同
- 问题B：src/utils.py 和 src/mock_llm.py 无接口定义
- 问题C：cost 字段定义了但指标中没用，开发窗口会困惑
- 问题D：interactions 计算方式在 identify_cases 中未定义

**影响范围**：
- `docs/api_contract.md` - 接口契约
- `docs/requirement.md` - 需求文档
- `CLAUDE.md` - 协作规范

**解决方案**：
1. 在 CLAUDE.md 中明确说明 generate_report 参数特殊性，并添加注意提示
2. 在 api_contract.md 中补充 mock_llm.py 的 `generate_analysis` 接口和 utils.py 的 `calculate_rate`、`format_number` 接口
3. 在 requirement.md 中明确说明 MVP 阶段不计算 cost 相关指标，cost 仅保留原始数据
4. 在 api_contract.md 的 identify_cases 部分补充 interactions、engagement_rate、conversion_rate 的计算公式和除零处理

**责任窗口**：产品经理窗口

**状态**：已解决

**相关文档**：
- `docs/api_contract.md` - 已更新至 v1.3
- `docs/requirement.md` - 已更新
- `CLAUDE.md` - 已更新

---

## [2026-05-28] 前端窗口实现 Streamlit 页面

**问题描述**：
前端窗口需要实现 Streamlit 主页面，包括文件上传、数据预览、指标展示、案例表格、报告生成等功能。需要遵循新的 API 接口规范（v1.3），使用统一的字典返回格式。

**影响范围**：
- `app.py` - Streamlit 主页面
- `src/components/` - 前端组件模块
- `requirements.txt` - 前端依赖

**解决方案**：
1. 创建 `src/components/` 目录，实现组件化开发：
   - `file_uploader.py`: 文件上传组件
   - `metrics_display.py`: 核心指标展示组件
   - `cases_table.py`: 案例表格展示组件
   - `report_viewer.py`: 报告展示组件
2. 更新 `app.py`，使用新的 API 接口规范：
   - 从 `src.data_processor` 导入函数
   - 使用统一的字典返回格式（`{"success": bool, ...}`）
   - 实现完整的数据处理流程
3. 更新 `requirements.txt`，添加前端依赖
4. 实现错误处理和用户友好的提示信息

**责任窗口**：前端窗口

**状态**：已解决

**相关文档**：
- `app.py` - Streamlit 主页面
- `src/components/` - 前端组件模块
- `requirements.txt` - 前端依赖
- `docs/api_contract.md` - API 接口契约（v1.3）

---

## [2026-05-28] 前端审查发现严重问题

**问题描述**：
前端 Review 窗口对 `frontend/streamlit-ui` 分支执行审查，发现 3 个严重问题和 2 个中等问题：

**严重问题**：
1. **导入模块错误**：app.py 从 `src.metrics` 和 `src.report_generator` 导入函数，违反 `api_contract.md` 规定应从 `src.data_processor` 导入
2. **包含复杂指标算法**：app.py 第 98-168 行手动计算大量指标，违反"app.py 只负责页面与调用"的职责边界
3. **接口返回值处理错误**：app.py 未按 `api_contract.md` 规定的字典格式处理返回值

**中等问题**：
1. **click_rate 字段不存在**：`sample_data.csv` 中没有 `clicks` 字段，但代码中引用了 `click_rate`
2. **缺少 README.md**：项目根目录没有 README 文件

**影响范围**：
- `app.py` — 主页面代码
- 页面无法正常运行，会导致崩溃
- 无法进入测试窗口

**解决方案**：
1. 修改 `app.py` 第 7-9 行，从 `src.data_processor` 导入所有函数
2. 删除 `app.py` 第 98-168 行的手动计算代码，直接使用 `compute_metrics` 返回的 metrics 字典
3. 修改 `app.py`，按 `api_contract.md` 处理接口返回值
4. 移除 `click_rate` 相关代码或与产品经理确认是否需要
5. 创建 `README.md` 文件

**责任窗口**：前端窗口

**状态**：已解决

**修复提交**：`41e8985 fix: 修复 app.py 导入和职责边界问题`

**解决方案**：
1. 修改 `app.py` 第 6 行，从 `src.data_processor` 导入所有函数（load_data, validate_columns, compute_metrics, identify_cases, generate_report）
2. 删除 `app.py` 第 94-165 行的手动计算代码，直接使用 `compute_metrics` 返回的 metrics 字典
3. 修改 `app.py`，按 `api_contract.md` 处理接口返回值，使用字典格式（`{"success": bool, ...}`）
4. 移除 `click_rate` 相关代码（MVP 阶段不需要）
5. 创建 `README.md` 文件（提交 `01b93cb`）

**相关文档**：
- `docs/review_frontend.md` — 前端审查报告
- `docs/api_contract.md` — API 接口契约（v1.3）
- `app.py` — 已修复的主页面
- `README.md` — 已创建的项目说明文件

---

## [2026-05-28] 后端窗口实现数据处理模块

**问题描述**：
后端窗口需要按照 api_contract.md v1.3 和 requirement.md 实现数据处理模块，包括数据加载、字段校验、指标计算、案例识别、报告生成等功能。

**影响范围**：
- `src/data_processor.py` - 核心数据处理模块
- `src/utils.py` - 工具函数模块
- `src/mock_llm.py` - Mock LLM 模块
- `data/sample_data.csv` - 示例数据
- `tests/test_data_processor.py` - 测试文件
- `requirements.txt` - 后端依赖

**解决方案**：
1. 创建 `src/data_processor.py`，实现所有接口函数：
   - `load_data(file_or_path)`: 支持 CSV/Excel，返回 dict
   - `validate_columns(df)`: 字段别名映射，返回 dict
   - `compute_metrics(df)`: 计算指标汇总，返回 dict
   - `identify_cases(df)`: 案例识别，返回 dict
   - `generate_report(summary, cases)`: 报告生成，返回 dict

2. 创建 `src/utils.py`，实现工具函数：
   - `calculate_rate(numerator, denominator)`: 安全除法
   - `format_number(value, format_type)`: 数字格式化

3. 创建 `src/mock_llm.py`，实现 Mock AI 分析：
   - `generate_analysis(analysis_type, data)`: 生成模拟分析文本

4. 创建 `data/sample_data.csv`，包含 10 条示例数据

5. 创建 `tests/test_data_processor.py`，包含 14 个测试用例

**遇到的问题**：
1. Bash heredoc 中的单引号冲突问题
2. 测试用例逻辑错误（文件不存在 vs 格式不支持）
3. Windows 终端中文乱码问题

**问题详情和解决方案**：
- 问题 1：使用 Write 工具替代 Bash heredoc 创建 Python 文件
- 问题 2：修改测试用例，先创建临时 .txt 文件再测试
- 问题 3：终端显示问题，不影响实际功能

**责任窗口**：后端窗口

**状态**：已解决

**相关文档**：
- `src/data_processor.py` - 核心数据处理模块
- `src/utils.py` - 工具函数模块
- `src/mock_llm.py` - Mock LLM 模块
- `data/sample_data.csv` - 示例数据
- `tests/test_data_processor.py` - 测试文件
- `docs/api_contract.md` - API 接口契约（v1.3）
- `docs/requirement.md` - 需求文档

---

## 记录模板

```markdown
## [YYYY-MM-DD] 问题标题

**问题描述**：
[详细描述问题的现象和影响]

**影响范围**：
[列出受影响的模块、功能或窗口]

**解决方案**：
[详细描述解决方案和实施步骤]

**责任窗口**：[后端窗口 / 前端窗口 / 测试窗口 / Review 窗口 / 产品经理窗口 / 主窗口]

**状态**：[待处理 / 处理中 / 已解决]

**相关文档**：
- [相关文档链接]
```

---

## 问题分类

### 接口变更
<!-- 记录接口契约的修改 -->

### Bug 记录
<!-- 记录 P0/P1 级别 Bug -->

### 越权事件
<!-- 记录窗口越权修改代码的事件 -->

### 流程问题
<!-- 记录协作流程中发现的问题 -->

### 技术决策
<!-- 记录重要的技术选型或架构决策 -->

---

## 统计

| 问题类型 | 总数 | 待处理 | 处理中 | 已解决 |
|----------|------|--------|--------|--------|
| 接口变更 | 0 | 0 | 0 | 0 |
| Bug 记录 | 0 | 0 | 0 | 0 |
| 越权事件 | 0 | 0 | 0 | 0 |
| 流程问题 | 0 | 0 | 0 | 0 |
| 技术决策 | 0 | 0 | 0 | 0 |
