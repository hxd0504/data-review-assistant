# 数据号效果复盘助手 MVP - 项目协作规范

## 项目概述

**项目名称**：数据号效果复盘助手 MVP
**项目定位**：面向运营团队的轻量级数据分析工具
**技术栈**：Streamlit + pandas + mock LLM
**项目路径**：`F:\个人网站\Streamlit`

---

## 1. 项目角色分工

### 角色定义

| 角色 | 窗口名称 | 职责 | 允许修改的文件 |
|------|----------|------|----------------|
| 产品经理 | 产品经理窗口 | 需求梳理、规范制定、验收标准 | CLAUDE.md, docs/, README.md, PROBLEMS-AND-SOLUTIONS.md |
| 后端开发 | 后端窗口 | 数据处理、指标计算、报告生成 | src/data_processor.py, src/mock_llm.py, src/utils.py |
| 前端开发 | 前端窗口 | Streamlit 页面、组件、交互 | app.py, src/components/, src/pages/ |
| 代码审查 | Review 窗口 | 代码审查、提出改进建议 | 不允许修改任何代码文件 |
| 测试验收 | 测试窗口 | 测试用例、Bug 报告、回归测试 | tests/ |
| 主控 | 主窗口 | 审核、合并、协调 | 不允许修改任何代码文件 |

### 职责边界

**产品经理窗口**：
- 编写和维护需求文档 (`docs/requirement.md`)
- 定义接口契约 (`docs/api_contract.md`)
- 制定协作规范 (本文件)
- 记录问题和解决方案 (`PROBLEMS-AND-SOLUTIONS.md`)
- **禁止**：编写或修改任何业务代码

**后端窗口**：
- 实现数据加载功能 (`src/data_processor.py::load_data`)
- 实现字段校验功能 (`src/data_processor.py::validate_columns`)
- 实现指标计算功能 (`src/data_processor.py::compute_metrics`)
- 实现案例识别功能 (`src/data_processor.py::identify_cases`)
- 实现报告生成功能 (`src/data_processor.py::generate_report`)
- 实现 Mock LLM (`src/mock_llm.py::generate_analysis`)
- **禁止**：修改 app.py、前端组件、测试文件

**注意**：`generate_report` 的参数与其他函数不同，接收 `summary` 和 `cases` 两个字典参数，不接收 `df`。详见 `docs/api_contract.md`。

**前端窗口**：
- 实现 Streamlit 主页面 (`app.py`)
- 实现页面组件和布局 (`src/components/`)
- 实现多页面路由 (`src/pages/`)
- **禁止**：修改 src/data_processor.py、src/mock_llm.py、测试文件

**Review 窗口**：
- 审查代码质量、命名规范、逻辑正确性
- 提出改进建议（在 PR 评论或 PROBLEMS-AND-SOLUTIONS.md 中）
- **禁止**：直接修改任何代码文件，必须退回对应开发窗口

**测试窗口**：
- 编写测试用例 (`tests/`)
- 执行测试并报告结果
- Bug 归因和报告
- **禁止**：修改任何业务代码，必须退回对应开发窗口

**主窗口**：
- 审核 PR 和代码变更
- 合并分支
- 协调各窗口工作
- **禁止**：直接修改任何代码文件

---

## 2. 禁止越权规则

### 绝对禁止

1. **任何窗口**不得修改不属于其职责范围的文件
2. **任何报错**（包括拼写、缩进、字符错误）必须退回对应开发窗口修改
3. **Review 窗口**和**测试窗口**发现问题后，不得自行修改，必须记录并退回
4. **主窗口**只做审核和合并，不做代码修改

### 越权处理

如果发现越权修改：
1. 立即回滚越权修改
2. 在 PROBLEMS-AND-SOLUTIONS.md 记录越权事件
3. 通知对应责任窗口进行正确修改

---

## 3. Git 分支规则

### 分支命名

```
main                    # 主分支，保持稳定
├── develop             # 开发分支，所有功能分支从此拉取
│   ├── feature/backend-data-processor    # 后端数据处理功能
│   ├── feature/frontend-streamlit-app    # 前端 Streamlit 页面
│   ├── feature/backend-mock-llm          # Mock LLM 实现
│   └── feature/frontend-components       # 前端组件
├── bugfix/xxx          # Bug 修复分支
└── docs/xxx            # 文档分支
```

### 分支权限

| 分支类型 | 创建权限 | 合并权限 | 合并方式 |
|----------|----------|----------|----------|
| main | 主窗口 | 主窗口 | PR + Review |
| develop | 主窗口 | 主窗口 | PR + Review |
| feature/* | 对应开发窗口 | 主窗口 | PR + Review |
| bugfix/* | 对应开发窗口 | 主窗口 | PR + Review |
| docs/* | 产品经理窗口 | 主窗口 | PR + Review |

### 提交规范

```
<type>(<scope>): <subject>

类型 (type):
- feat: 新功能
- fix: 修复 Bug
- docs: 文档变更
- style: 代码格式（不影响逻辑）
- refactor: 重构
- test: 测试相关
- chore: 构建/工具变更

范围 (scope):
- backend: 后端相关
- frontend: 前端相关
- data: 数据处理
- report: 报告生成
- ui: 界面相关

示例:
- feat(backend): 实现 load_data 函数
- fix(frontend): 修复文件上传组件样式问题
- docs: 更新需求文档
```

---

## 4. 文件修改边界

### 文件所有权

```
F:\个人网站\Streamlit\
├── CLAUDE.md                           # 产品经理窗口
├── README.md                           # 产品经理窗口（项目定位部分）
├── PROBLEMS-AND-SOLUTIONS.md           # 产品经理窗口
├── app.py                              # 前端窗口
├── requirements.txt                    # 后端窗口（依赖管理）
├── docs/
│   ├── requirement.md                  # 产品经理窗口
│   └── api_contract.md                 # 产品经理窗口
├── src/
│   ├── __init__.py                     # 后端窗口
│   ├── data_processor.py               # 后端窗口
│   ├── mock_llm.py                     # 后端窗口
│   ├── utils.py                        # 后端窗口
│   └── components/
│       ├── __init__.py                 # 前端窗口
│       ├── file_uploader.py            # 前端窗口
│       ├── metrics_display.py          # 前端窗口
│       ├── cases_table.py              # 前端窗口
│       └── report_viewer.py            # 前端窗口
├── tests/
│   ├── __init__.py                     # 测试窗口
│   ├── test_data_processor.py          # 测试窗口
│   ├── test_mock_llm.py               # 测试窗口
│   └── test_integration.py            # 测试窗口
└── data/
    └── sample_data.csv                 # 后端窗口（示例数据）
```

---

## 5. 开发流程

### 标准开发流程

```
1. 需求确认
   └── 产品经理窗口输出需求文档和接口契约

2. 任务分配
   └── 主窗口根据需求文档分配任务到各开发窗口

3. 并行开发
   ├── 后端窗口：实现 src/data_processor.py 等
   └── 前端窗口：实现 app.py 和组件

4. 代码审查
   └── Review 窗口审查代码，提出建议

5. 测试验收
   └── 测试窗口编写和执行测试

6. 问题修复
   └── 开发窗口根据审查和测试反馈修复问题

7. 合并上线
   └── 主窗口审核并合并到 main 分支
```

### 开发顺序

**Phase 1: 基础架构**
1. 后端窗口：实现 `load_data` 和 `validate_columns`
2. 前端窗口：实现基础页面和文件上传组件
3. 测试窗口：编写数据加载相关测试

**Phase 2: 核心功能**
1. 后端窗口：实现 `compute_metrics` 和 `identify_cases`
2. 前端窗口：实现指标展示和案例表格组件
3. 测试窗口：编写指标计算和案例识别测试

**Phase 3: 报告生成**
1. 后端窗口：实现 `generate_report` 和 `mock_llm`
2. 前端窗口：实现报告展示和下载组件
3. 测试窗口：编写报告生成测试

**Phase 4: 集成测试**
1. 测试窗口：编写端到端集成测试
2. Review 窗口：全面代码审查
3. 主窗口：审核并合并

---

## 6. Review 流程

### Review 检查清单

**代码质量**：
- 命名规范（函数、变量、类名）
- 代码注释（必要时添加）
- 函数长度（单个函数不超过 50 行）
- 重复代码（是否有可提取的公共逻辑）

**功能正确性**：
- 是否符合接口契约 (`docs/api_contract.md`)
- 边界情况处理（空值、异常值）
- 错误处理（是否有明确的错误信息）

**安全性**：
- 文件路径处理（防止路径遍历）
- 输入验证（防止注入攻击）

### Review 流程

1. 开发窗口提交 PR
2. Review 窗口进行代码审查
3. 如果有问题：
   - 在 PR 中评论具体问题
   - 通知对应开发窗口修改
   - **不得自行修改代码**
4. 如果通过：
   - 通知主窗口进行最终审核
5. 主窗口审核通过后合并

---

## 7. 测试流程

### 测试覆盖要求

| 函数 | 测试用例数 | 必须覆盖场景 |
|------|------------|--------------|
| load_data | ≥5 | CSV、Excel、空文件、格式错误、文件不存在 |
| validate_columns | ≥5 | 完整字段、缺少必填、字段别名、类型错误 |
| compute_metrics | ≥4 | 正常数据、空数据、单条数据、极端值 |
| identify_cases | ≥4 | 正常数据、数据量不足、边界值 |
| generate_report | ≥3 | 正常生成、空数据、异常数据 |

### 测试流程

1. 测试窗口编写测试用例
2. 执行测试并记录结果
3. 如果发现 Bug：
   - 记录 Bug 详情（复现步骤、期望结果、实际结果）
   - 归因到具体函数和窗口
   - 通知对应开发窗口修复
   - **不得自行修改业务代码**
4. 开发窗口修复后，测试窗口进行回归测试
5. 所有测试通过后，通知主窗口

---

## 8. 合并流程

### 合并条件

**必须满足以下所有条件**：
1. Review 窗口审查通过
2. 测试窗口所有测试通过
3. 无 P0/P1 级别 Bug
4. 代码符合接口契约
5. 文档已更新（如有接口变更）

### 合并流程

```
1. 开发窗口提交 PR 到 develop 分支
2. Review 窗口审查代码
3. 测试窗口执行测试
4. 如果有问题：
   ├── Review 窗口或测试窗口提出问题
   ├── 开发窗口修复问题
   └── 回到步骤 2
5. 如果通过：
   ├── Review 窗口批准 PR
   ├── 测试窗口确认测试通过
   └── 主窗口合并 PR
6. 主窗口定期将 develop 合并到 main
```

---

## 9. 问题记录规则

所有问题和解决方案记录在 `PROBLEMS-AND-SOLUTIONS.md` 文件中。

### 必须记录的问题

1. **接口变更**：接口契约的任何修改
2. **Bug 记录**：所有 P0/P1 级别 Bug
3. **越权事件**：任何窗口越权修改代码的事件
4. **流程问题**：协作流程中发现的问题
5. **技术决策**：重要的技术选型或架构决策

---

## 修订记录

| 版本 | 日期 | 修订内容 | 修订人 |
|------|------|----------|--------|
| v1.0 | 2026-05-27 | 初始版本 | 产品经理窗口 |
| v1.1 | 2026-05-27 | 统一示例数据文件名为 sample_data.csv | 产品经理窗口 |
