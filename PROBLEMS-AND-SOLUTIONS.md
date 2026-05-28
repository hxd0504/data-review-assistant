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
1. 修改 `app.py` 第 7 行，从 `src.data_processor` 导入所有函数
2. 删除 `app.py` 第 98-168 行的手动计算代码，直接使用 `compute_metrics` 返回的 metrics 字典
3. 修改 `app.py`，按 `api_contract.md` 处理接口返回值
4. 移除 `click_rate` 相关代码或与产品经理确认是否需要
5. 创建 `README.md` 文件

**责任窗口**：前端窗口

**状态**：已解决

**修复提交**：`4be7c36 fix: 修复前端审查发现的问题`

**相关文档**：
- `docs/review_frontend.md` — 前端审查报告
- `docs/api_contract.md` — API 接口契约（v1.3）
- `app.py` — 已修复的主页面

---

## [2026-05-28] 前端二次审查发现致命问题

**问题描述**：
前端 Review 窗口二次审查发现，虽然 app.py 已修复导入语句，但 `src/data_processor.py` 文件不存在于 `frontend/streamlit-ui` 分支。该文件仅存在于 `backend/metrics-and-report` 分支（提交 `73897e9`）。

**影响范围**：
- `app.py` — 主页面代码
- 页面完全无法启动（ModuleNotFoundError）
- 所有功能不可用

**解决方案**：
1. 由主窗口执行分支合并：`git merge backend/metrics-and-report`
2. 或由后端窗口 cherry-pick 提交 `73897e9` 到前端分支
3. 前端窗口创建 README.md 文件

**责任窗口**：主窗口（执行合并）/ 前端窗口（创建 README.md）

**状态**：已解决

**解决方案**：
1. 前端窗口已创建 `README.md` 文件（提交 `01b93cb`）
2. `src/data_processor.py` 需由主窗口执行分支合并：`git merge backend/metrics-and-report`

**相关文档**：
- `docs/review_frontend.md` — 前端二次审查报告
- `backend/metrics-and-report` 分支 — 包含 `src/data_processor.py`
- `README.md` — 已创建的项目说明文件

---

## [2026-05-28] 后端代码审查发现 3 项必须修改问题

**问题描述**：
后端 Review 窗口对 `backend/metrics-and-report` 分支执行审查，发现 3 项必须修改问题和 6 项建议修改问题。

**必须修改项**：
1. **越权创建测试文件（P0）**：后端窗口创建了 `tests/test_data_processor.py`，违反 CLAUDE.md 文件所有权规则，tests/ 属于测试窗口
2. **calculate_rate 不处理 NaN/inf（P1）**：`src/utils.py` 的 `calculate_rate` 函数在输入为 NaN 时返回 NaN，输入为 inf 时返回 inf，违反"不返回 NaN/inf"的契约
3. **测试用例数不足（P1）**：仅 14 个用例，CLAUDE.md 要求 ≥21 个，且缺少空文件、Excel、别名冲突、单条数据等关键场景

**建议修改项**：
1. compute_metrics 裸 except 应缩小范围
2. 静默 coerce 非数值数据应提示用户
3. _generate_action_section 硬编码阈值与 mock_llm 不一致
4. mock_llm 数据提取假设特定 dict 结构缺乏防御
5. 测试文件使用相对路径换环境可能失败
6. sample_data.csv 缺少 cost 可选字段

**影响范围**：
- `src/utils.py` — calculate_rate 函数
- `tests/test_data_processor.py` — 越权文件，需删除
- 测试覆盖率不足

**解决方案**：
1. 后端窗口删除 `tests/test_data_processor.py`（M-1 已完成）
2. 后端窗口修复 `src/utils.py` 的 calculate_rate 函数，增加 NaN/inf 检查（M-2 已完成）
3. 测试窗口根据接口契约重新编写测试，补足用例数（M-3 待测试窗口处理）

**责任窗口**：后端窗口

**状态**：已解决（M-1 和 M-2 已修复，M-3 待测试窗口）

**修复提交**：`4fedfd8 fix(backend): address review findings M-1 and M-2`

**相关文档**：
- `docs/review_backend.md` — 后端审查报告
- `docs/api_contract.md` — API 接口契约（v1.3）

---

## [2026-05-28] 前端三次审查发现后端文件仍未合并

**问题描述**：
前端 Review 窗口三次审查发现，虽然用户报告"页面测试成功"，但实际检查 `frontend/streamlit-ui` 分支，`src/data_processor.py`、`src/utils.py`、`src/mock_llm.py` 文件仍然不存在。

**验证结果**：
```bash
$ ls -la src/
data_loader.py
metrics.py
report_generator.py

# 缺失文件
src/data_processor.py  ❌
src/utils.py           ❌
src/mock_llm.py        ❌
```

**影响范围**：
- `app.py` — 主页面代码
- 页面无法启动（ModuleNotFoundError）
- 所有功能不可用

**解决方案**：
主窗口执行分支合并：
```bash
git merge main
# 或
git merge backend/metrics-and-report
```

**责任窗口**：主窗口

**状态**：已解决（main 分支已合并后端代码，commit `8984fee`）

**相关文档**：
- `docs/review_frontend.md` — 前端三次审查报告

---

## [2026-05-28] 测试窗口发现测试用例严重问题

**问题描述**：
测试窗口执行测试时发现，`tests/test_metrics.py` 存在两个 P1 级别问题：
1. 测试用例测试的是旧模块 `src.metrics`，而非应用实际使用的 `src.data_processor`
2. 测试用例数不足（8 个 vs CLAUDE.md §7 要求的 ≥21 个）

**详细分析**：
- `tests/test_metrics.py` 从 `src.metrics` 导入 `compute_metrics` 和 `identify_cases`
- `app.py` 从 `src.data_processor` 导入 `load_data, validate_columns, compute_metrics, identify_cases, generate_report`
- 两个模块的接口完全不同：
  - 旧 `compute_metrics` 返回 DataFrame，新版本返回 `{"success": bool, "metrics": dict, ...}`
  - 旧 `identify_cases` 返回 `{"top5": list, ...}`，新版本返回 `{"success": bool, "cases": dict, ...}`
- 新模块 `src/data_processor.py` 的实际测试覆盖率为零

**影响范围**：
- `tests/test_metrics.py` — 测试目标错误
- 新模块（`src/data_processor.py`, `src/utils.py`, `src/mock_llm.py`）无测试覆盖
- 无法满足 CLAUDE.md §7 的测试覆盖要求

**解决方案**：
1. 测试窗口重写测试文件，改为测试 `src/data_processor.py`（`tests/` 归属测试窗口，见 CLAUDE.md 文件所有权表）
2. 补足测试用例至 ≥21 个，覆盖全部 5 个 API 函数 + 2 个工具函数
3. 建议同时删除或标记废弃的旧模块（`src/metrics.py`, `src/data_loader.py`, `src/report_generator.py`）

**责任窗口**：测试窗口（后端窗口越权创建测试文件属 M-1 问题，已修复；测试文件的编写和修改权归属测试窗口）

**状态**：已解决

**解决方案**：
1. 测试窗口删除 `tests/test_metrics.py`（旧文件，测试 `src.metrics`）
2. 测试窗口新建 `tests/test_data_processor.py`，测试 `src/data_processor.py` + `src/utils.py` + `src/mock_llm.py`
3. 测试用例从 8 个增至 38 个，覆盖全部 5 个 API 函数 + 2 个工具函数 + 1 个 mock 函数
4. 使用 `Path(__file__).parent.parent` 构造绝对路径，避免工作目录依赖
5. 38/38 测试全部通过

**相关文档**：
- `docs/test_report.md` — 测试报告（已更新）
- `docs/review_backend.md` — 后端审查报告（M-3 已完成）

---

## [2026-05-28] src 命名空间冲突

**问题描述**：
`site-packages` 中存在 `src` 目录（cn2an 包残留），导致 Python 导入 `src` 时产生命名空间冲突。直接执行 `python -c "import src.data_processor"` 会失败，但 pytest 和 Streamlit 因路径处理不同不受影响。

**影响范围**：
- 直接 Python 脚本导入 `src` 模块失败
- pytest 和 Streamlit 不受影响

**解决方案**：
1. 清理 `site-packages/src` 目录（cn2an 残留），或
2. 在 `requirements.txt` 中明确依赖版本避免冲突，或
3. 使用 `pip install -e .` 将项目安装为可编辑包

**责任窗口**：后端窗口（requirements.txt 管理）

**状态**：待处理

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
| Bug 记录 | 2 | 0 | 0 | 2 |
| 越权事件 | 1 | 0 | 0 | 1 |
| 流程问题 | 0 | 0 | 0 | 0 |
| 技术决策 | 0 | 0 | 0 | 0 |
