# 测试报告

## 测试时间
2026-05-28 11:10（更新 — 数据变更后回归测试）

## 当前分支/commit
- 分支：`main`
- 最新 commit：`a270134 data: change sample_data.csv to game/effect account content`
- Python：3.13.9
- 依赖：全部已安装（streamlit, pandas, numpy, openpyxl, pytest）

---

## 测试结论：✅ 通过（附 P2 建议项）

全部 38 个测试用例通过，覆盖 5 个核心 API 函数 + utils + mock_llm，满足 CLAUDE.md §7 要求（≥21）。后端功能正常，前端页面可启动。数据变更（游戏/效果号内容）后回归测试全部通过。

---

## 1. 环境测试

| 测试项 | 结果 | 说明 |
|--------|------|------|
| `python --version` | ✅ 通过 | Python 3.13.9 |
| `pip install -r requirements.txt` | ✅ 通过 | 5 个依赖全部已安装 |

---

## 2. 单元测试

| 测试项 | 结果 | 说明 |
|--------|------|------|
| `pytest tests/ -v` | ✅ 通过 | 38/38 通过，耗时 0.49s |

### 测试用例分布

| 函数 | 用例数 | 要求 | 状态 |
|------|--------|------|------|
| `load_data` | 7 | ≥5 | ✅ |
| `validate_columns` | 6 | ≥5 | ✅ |
| `compute_metrics` | 6 | ≥4 | ✅ |
| `identify_cases` | 5 | ≥4 | ✅ |
| `generate_report` | 3 | ≥3 | ✅ |
| `calculate_rate` + `format_number` | 8 | — | ✅ |
| `generate_analysis` | 3 | — | ✅ |
| **合计** | **38** | **≥21** | ✅ |

### 测试文件变更说明

- 删除 `tests/test_metrics.py`（旧文件，测试 `src.metrics` 模块，与应用使用的 `src.data_processor` 不一致）
- 新建 `tests/test_data_processor.py`（测试窗口编写，测试 `src/data_processor.py` + `src/utils.py` + `src/mock_llm.py`）
- 使用 `Path(__file__).parent.parent` 构造绝对路径，避免工作目录依赖

---

## 3. 启动测试

| 测试项 | 结果 | 说明 |
|--------|------|------|
| `streamlit run app.py` | ✅ 通过 | 启动成功，端口可访问 |
| 页面可访问 | ✅ 通过 | HTTP 200 |
| 框架检测 | ✅ 通过 | Streamlit 框架正常加载 |
| 启动警告 | ⚠️ 非关键 | `Failed to scan component manifests`（Streamlit 框架级警告，不影响功能） |

---

## 4. 数据测试

| 测试项 | 结果 | 说明 |
|--------|------|------|
| 默认 `sample_data.csv` 加载 | ✅ 通过 | 10 行数据，7 必填字段完整 |
| CSV 加载 | ✅ 通过 | 正常解析 |
| Excel 加载 (.xlsx) | ✅ 通过 | openpyxl 正确解析 |
| 字段校验通过 | ✅ 通过 | 所有必填字段存在 |
| 中文别名映射 | ✅ 通过 | 播放量→views 等 7 个别名全部正确映射 |
| 别名映射记录 | ✅ 通过 | column_mapping 记录原始→标准映射 |
| 缺字段数据提示错误 | ✅ 通过 | 返回 `missing_required` 列表，`success=False` |
| 不存在文件 | ✅ 通过 | 返回 `success=False`，消息包含"不存在" |
| 空文件（有表头无数据） | ✅ 通过 | 返回 `success=False`，消息包含"空" |
| 不支持格式 (.txt) | ✅ 通过 | 返回 `success=False`，消息包含"不支持" |
| views=0 除零处理 | ✅ 通过 | engagement_rate=0.0, conversion_rate=0.0 |
| NaN 输入处理 | ✅ 通过 | calculate_rate(NaN, 100) → 0.0 |
| inf 输入处理 | ✅ 通过 | calculate_rate(inf, 100) → 0.0 |
| 单条数据计算 | ✅ 通过 | metrics 和 cases 均正常返回 |
| 数据量 < top_n | ✅ 通过 | 返回实际数量 |
| 空案例数据报告生成 | ✅ 通过 | 不崩溃，返回有效报告 |

---

## 5. 页面测试

| 测试项 | 结果 | 说明 |
|--------|------|------|
| 页面启动 | ✅ 通过 | 无 ImportError |
| 数据预览 | ✅ 通过 | `st.dataframe(df.head(10))` |
| 核心指标展示 | ✅ 通过 | `render_metrics_display(metrics)` |
| Top 5 展示 | ✅ 通过 | `render_cases_tables(cases_result)` |
| Bottom 5 展示 | ✅ 通过 | 同上 |
| 高播放低转化展示 | ✅ 通过 | 同上 |
| 低播放高转化展示 | ✅ 通过 | 同上 |
| AI 复盘报告展示 | ✅ 通过 | `render_report_viewer(report_result)` |
| 缺字段错误提示 | ✅ 通过 | `st.error(validate_result["message"])` |
| 空数据不崩溃 | ✅ 通过 | 有空值检查逻辑 |

---

## 5.1 数据变更回归测试

`sample_data.csv` 已从 AI/办公内容变更为游戏/效果号内容，新增 `tags`、`platform` 可选字段。

| 测试项 | 结果 | 说明 |
|--------|------|------|
| 新数据加载 | ✅ 通过 | 10 行，11 列 |
| 字段校验 | ✅ 通过 | 7 必填字段完整，`missing_optional=['cost']` |
| 新可选字段（tags, platform） | ✅ 通过 | 不影响核心流程 |
| 指标计算 | ✅ 通过 | 总播放量=155,000，互动率=3.13%，转化率=0.08% |
| 案例识别 | ✅ 通过 | top=5, hi_lo=2, lo_hi=1 |
| 报告生成 | ✅ 通过 | 1560 字符，6 章节完整 |
| 全量测试回归 | ✅ 通过 | 38/38 全部通过 |

---

## 6. P2 建议项（非阻塞）

### P2-1: validate_columns 标准列名大小写匹配

**严重级别**：P2（建议）

**描述**：`validate_columns` 对标准列名（如 "views"）的匹配是精确匹配，不区分大小写仅对别名生效。如果用户文件列名为 "Views"（首字母大写），既不匹配标准列名 "views"，也不在别名列表中，校验会失败。

**当前行为**：
- `"播放量"` → `"views"` ✅（别名匹配，不区分大小写）
- `"Views"` → 失败 ❌（不是标准列名，也不在别名列表中）

**建议**：后端窗口在 `validate_columns` 中对标准列名也做大小写不敏感匹配，或在别名列表中增加大小写变体。

**归因**：后端窗口

---

## 问题归因汇总

| 编号 | 优先级 | 问题 | 状态 | 归因 |
|------|--------|------|------|------|
| T-1 | P1 | 测试用例测试旧模块 | ✅ 已修复 | 测试窗口已重写 |
| T-2 | P1 | 测试用例数不足（8→38） | ✅ 已修复 | 测试窗口已补全 |
| T-3 | P2 | `docs/review_frontend.md` 结论过时 | ⏳ 待处理 | 前端窗口 |
| T-4 | P2 | `src/` 存在两套模块易混淆 | ⏳ 待处理 | 后端窗口 |
| T-5 | P2 | `site-packages` src 命名空间冲突 | ⏳ 待处理 | 后端窗口 |
| T-6 | P2 | `validate_columns` 标准列名大小写匹配 | ⏳ 待处理 | 后端窗口 |

---

## 前置检查结果

| 前置步骤 | 结果 |
|----------|------|
| `git pull` | ⚠️ 无远程仓库（本地仓库，main 分支已合并后端代码） |
| 后端 Review 通过 | ✅ 有条件通过（M-1/M-2 已修复，M-3 已由测试窗口完成） |
| 前端 Review 通过 | ⚠️ 文档结论为"需修改"，但 main 分支代码已修复该问题 |
| 阅读 `CLAUDE.md` | ✅ 已读 |
| 阅读 `docs/requirement.md` | ✅ 已读 |
| 阅读 `docs/api_contract.md` | ✅ 已读 |

---

## 是否允许主窗口终审

**允许。**

### 全部通过项
1. ✅ 环境测试（Python 3.13.9，依赖全部安装）
2. ✅ 单元测试（38/38 通过，覆盖全部 API 函数，满足 ≥21 要求）
3. ✅ 启动测试（`streamlit run app.py` 成功）
4. ✅ 数据测试（CSV/Excel/缺字段/空文件/别名映射/除零/NaN/inf 全部通过）
5. ✅ 页面测试（核心指标/Top/Bottom/异常案例/AI 报告代码逻辑正确）
6. ✅ 后端 5 个 API 函数全链路验证通过

### 非阻塞建议项（P2，不阻塞终审）
- T-3: 前端审查文档过时（前端窗口更新）
- T-4: 旧模块未清理（后端窗口清理）
- T-5: site-packages 命名空间冲突（后端窗口处理）
- T-6: validate_columns 标准列名大小写匹配（后端窗口优化）
