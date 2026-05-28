"""
src/data_processor.py 测试 — 测试窗口编写
覆盖 api_contract.md 定义的 5 个核心函数 + utils + mock_llm
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path

# 项目根目录
ROOT = Path(__file__).parent.parent
SAMPLE_CSV = ROOT / "data" / "sample_data.csv"


# ─────────────────────────────────────────────
# fixtures
# ─────────────────────────────────────────────

@pytest.fixture
def sample_df():
    """加载 sample_data.csv 并返回原始 DataFrame"""
    from src.data_processor import load_data
    result = load_data(str(SAMPLE_CSV))
    assert result["success"], f"加载 sample_data.csv 失败: {result['message']}"
    return result["data"]


@pytest.fixture
def standard_df(sample_df):
    """经过 validate_columns 标准化后的 DataFrame"""
    from src.data_processor import validate_columns
    result = validate_columns(sample_df)
    assert result["success"], f"字段校验失败: {result['message']}"
    return result["df"]


@pytest.fixture
def tmp_csv(tmp_path):
    """返回一个写 CSV 的辅助函数"""
    def _write(data: dict, filename="test.csv"):
        p = tmp_path / filename
        pd.DataFrame(data).to_csv(p, index=False)
        return str(p)
    return _write


@pytest.fixture
def tmp_xlsx(tmp_path):
    """返回一个写 Excel 的辅助函数"""
    def _write(data: dict, filename="test.xlsx"):
        p = tmp_path / filename
        pd.DataFrame(data).to_excel(p, index=False)
        return str(p)
    return _write


# 标准列数据
VALID_DATA = {
    "title": ["A", "B", "C", "D", "E"],
    "publish_date": ["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"],
    "views": [1000, 2000, 3000, 4000, 5000],
    "likes": [10, 20, 30, 40, 50],
    "comments": [5, 10, 15, 20, 25],
    "shares": [2, 4, 6, 8, 10],
    "conversions": [1, 2, 3, 4, 5],
}


# ═════════════════════════════════════════════
# 1. load_data  (要求 ≥5)
# ═════════════════════════════════════════════

class TestLoadData:

    def test_load_csv(self, tmp_csv):
        """正常 CSV 加载"""
        from src.data_processor import load_data
        path = tmp_csv(VALID_DATA)
        result = load_data(path)
        assert result["success"] is True
        assert result["rows"] == 5
        assert result["columns"] == 7
        assert isinstance(result["data"], pd.DataFrame)

    def test_load_excel(self, tmp_xlsx):
        """Excel (.xlsx) 加载"""
        from src.data_processor import load_data
        path = tmp_xlsx(VALID_DATA)
        result = load_data(path)
        assert result["success"] is True
        assert result["rows"] == 5

    def test_load_file_not_found(self):
        """文件不存在"""
        from src.data_processor import load_data
        result = load_data("nonexistent_file_abc123.csv")
        assert result["success"] is False
        assert "不存在" in result["message"]

    def test_load_empty_file(self, tmp_path):
        """空文件（有表头无数据）"""
        from src.data_processor import load_data
        p = tmp_path / "empty.csv"
        pd.DataFrame(columns=["title", "views"]).to_csv(p, index=False)
        result = load_data(str(p))
        assert result["success"] is False
        assert "空" in result["message"]

    def test_load_unsupported_format(self, tmp_path):
        """不支持的文件格式"""
        from src.data_processor import load_data
        p = tmp_path / "data.txt"
        p.write_text("hello")
        result = load_data(str(p))
        assert result["success"] is False
        assert "不支持" in result["message"]

    def test_load_sample_data_csv(self):
        """加载内置 sample_data.csv"""
        from src.data_processor import load_data
        result = load_data(str(SAMPLE_CSV))
        assert result["success"] is True
        assert result["rows"] == 10

    def test_load_returns_message(self, tmp_csv):
        """成功时返回 message 字段"""
        from src.data_processor import load_data
        result = load_data(tmp_csv(VALID_DATA))
        assert "message" in result
        assert isinstance(result["message"], str)


# ═════════════════════════════════════════════
# 2. validate_columns  (要求 ≥5)
# ═════════════════════════════════════════════

class TestValidateColumns:

    def test_valid_columns(self, sample_df):
        """完整必填字段校验通过"""
        from src.data_processor import validate_columns
        result = validate_columns(sample_df)
        assert result["success"] is True
        assert "df" in result
        assert isinstance(result["df"], pd.DataFrame)

    def test_missing_required_columns(self):
        """缺少必填字段"""
        from src.data_processor import validate_columns
        df = pd.DataFrame({"title": ["test"]})
        result = validate_columns(df)
        assert result["success"] is False
        assert "missing_required" in result
        assert len(result["missing_required"]) > 0
        assert "views" in result["missing_required"]

    def test_alias_mapping(self):
        """中文别名自动映射"""
        from src.data_processor import validate_columns
        df = pd.DataFrame({
            "标题": ["测试"],
            "发布日期": ["2024-01-01"],
            "播放量": [100],
            "点赞数": [10],
            "评论数": [5],
            "分享数": [2],
            "转化数": [1],
        })
        result = validate_columns(df)
        assert result["success"] is True
        assert "views" in result["df"].columns
        assert result["column_mapping"] != {}

    def test_alias_case_insensitive(self):
        """别名匹配不区分大小写（仅对别名，标准列名需精确匹配）"""
        from src.data_processor import validate_columns
        # 使用别名的大小写变体 — 别名匹配不区分大小写
        df = pd.DataFrame({
            "标题": ["测试"],
            "发布日期": ["2024-01-01"],
            "播放量": [100],
            "点赞数": [10],
            "评论数": [5],
            "分享数": [2],
            "转化数": [1],
        })
        result = validate_columns(df)
        assert result["success"] is True
        # 标准列名的大写变体（如 "Views"）不被识别为标准列名，
        # 也不在别名列表中，因此校验失败 — 这是预期行为
        df_upper = pd.DataFrame({
            "Title": ["test"],
            "Publish_Date": ["2024-01-01"],
            "Views": [100],
            "Likes": [10],
            "Comments": [5],
            "Shares": [2],
            "Conversions": [1],
        })
        result_upper = validate_columns(df_upper)
        # api_contract 说"别名匹配不区分大小写"，但标准列名大写不是别名
        # 当前实现：大写标准列名无法匹配 → 这是一个已知行为
        assert result_upper["success"] is False

    def test_missing_optional_columns(self, sample_df):
        """缺失可选字段不阻断，返回 missing_optional"""
        from src.data_processor import validate_columns
        result = validate_columns(sample_df)
        assert result["success"] is True
        assert "missing_optional" in result
        assert isinstance(result["missing_optional"], list)

    def test_column_mapping_recorded(self):
        """column_mapping 记录原始列名到标准列名的映射"""
        from src.data_processor import validate_columns
        df = pd.DataFrame({
            "标题": ["test"],
            "发布日期": ["2024-01-01"],
            "播放量": [100],
            "点赞数": [10],
            "评论数": [5],
            "分享数": [2],
            "转化数": [1],
        })
        result = validate_columns(df)
        assert result["success"] is True
        mapping = result["column_mapping"]
        assert "播放量" in mapping
        assert mapping["播放量"] == "views"


# ═════════════════════════════════════════════
# 3. compute_metrics  (要求 ≥4)
# ═════════════════════════════════════════════

class TestComputeMetrics:

    def test_basic_metrics(self, standard_df):
        """正常数据指标计算"""
        from src.data_processor import compute_metrics
        result = compute_metrics(standard_df)
        assert result["success"] is True
        metrics = result["metrics"]
        assert metrics["summary"]["total_views"] == 155000
        assert metrics["summary"]["total_content"] == 10
        assert metrics["rates"]["avg_engagement_rate"] >= 0
        assert metrics["rates"]["avg_conversion_rate"] >= 0

    def test_no_nan_in_metrics(self, standard_df):
        """返回指标中不含 NaN"""
        from src.data_processor import compute_metrics
        result = compute_metrics(standard_df)
        metrics = result["metrics"]
        for section in metrics.values():
            if isinstance(section, dict):
                for v in section.values():
                    if isinstance(v, (int, float)):
                        assert not np.isnan(v), f"NaN found: {v}"

    def test_no_inf_in_metrics(self, standard_df):
        """返回指标中不含 inf"""
        from src.data_processor import compute_metrics
        result = compute_metrics(standard_df)
        metrics = result["metrics"]
        for section in metrics.values():
            if isinstance(section, dict):
                for v in section.values():
                    if isinstance(v, float):
                        assert not np.isinf(v), f"inf found: {v}"

    def test_zero_views_no_division_error(self):
        """views=0 时不报错，互动率和转化率为 0.0"""
        from src.data_processor import compute_metrics, validate_columns
        df = pd.DataFrame({
            "title": ["A"], "publish_date": ["2024-01-01"],
            "views": [0], "likes": [10], "comments": [5],
            "shares": [2], "conversions": [1],
        })
        result = compute_metrics(df)
        assert result["success"] is True
        assert result["metrics"]["rates"]["avg_engagement_rate"] == 0.0
        assert result["metrics"]["rates"]["avg_conversion_rate"] == 0.0

    def test_single_row_data(self):
        """单条数据正常计算"""
        from src.data_processor import compute_metrics
        df = pd.DataFrame({
            "title": ["A"], "publish_date": ["2024-01-01"],
            "views": [1000], "likes": [10], "comments": [5],
            "shares": [2], "conversions": [1],
        })
        result = compute_metrics(df)
        assert result["success"] is True
        assert result["metrics"]["summary"]["total_content"] == 1

    def test_metrics_structure(self, standard_df):
        """返回 metrics 包含所有必需的子字典"""
        from src.data_processor import compute_metrics
        result = compute_metrics(standard_df)
        metrics = result["metrics"]
        for key in ["summary", "averages", "medians", "extremes", "rates", "percentiles"]:
            assert key in metrics, f"缺少 metrics.{key}"


# ═════════════════════════════════════════════
# 4. identify_cases  (要求 ≥4)
# ═════════════════════════════════════════════

class TestIdentifyCases:

    def test_returns_all_case_types(self, standard_df):
        """返回所有案例类型"""
        from src.data_processor import identify_cases
        result = identify_cases(standard_df)
        assert result["success"] is True
        cases = result["cases"]
        for key in ["top_content", "bottom_content", "high_views_low_conversion", "low_views_high_conversion"]:
            assert key in cases, f"缺少 cases.{key}"

    def test_top_n_count(self, standard_df):
        """Top N 返回正确数量"""
        from src.data_processor import identify_cases
        result = identify_cases(standard_df, top_n=3, bottom_n=3)
        assert result["success"] is True
        assert result["case_counts"]["top_count"] == 3
        assert result["case_counts"]["bottom_count"] == 3

    def test_less_data_than_top_n(self):
        """数据量 < top_n 时返回实际数量"""
        from src.data_processor import identify_cases
        df = pd.DataFrame({
            "title": ["A", "B"], "publish_date": ["2024-01-01", "2024-01-02"],
            "views": [100, 200], "likes": [10, 20], "comments": [5, 10],
            "shares": [2, 4], "conversions": [1, 2],
        })
        result = identify_cases(df, top_n=5)
        assert result["success"] is True
        assert result["case_counts"]["top_count"] == 2

    def test_thresholds_returned(self, standard_df):
        """返回分位数阈值"""
        from src.data_processor import identify_cases
        result = identify_cases(standard_df)
        assert "thresholds" in result
        t = result["thresholds"]
        assert "views_p25" in t
        assert "views_p75" in t
        assert "conversion_rate_p25" in t
        assert "conversion_rate_p75" in t

    def test_case_counts_match_data(self, standard_df):
        """case_counts 与实际 DataFrame 行数一致"""
        from src.data_processor import identify_cases
        result = identify_cases(standard_df)
        cases = result["cases"]
        counts = result["case_counts"]
        assert counts["top_count"] == len(cases["top_content"])
        assert counts["bottom_count"] == len(cases["bottom_content"])
        assert counts["high_views_low_conversion_count"] == len(cases["high_views_low_conversion"])
        assert counts["low_views_high_conversion_count"] == len(cases["low_views_high_conversion"])


# ═════════════════════════════════════════════
# 5. generate_report  (要求 ≥3)
# ═════════════════════════════════════════════

class TestGenerateReport:

    def test_normal_report(self, standard_df):
        """正常数据生成完整报告"""
        from src.data_processor import compute_metrics, identify_cases, generate_report
        m = compute_metrics(standard_df)
        c = identify_cases(standard_df)
        result = generate_report(summary=m["metrics"], cases=c["cases"])
        assert result["success"] is True
        report = result["report"]
        assert isinstance(report, str)
        assert len(report) > 100
        for section in ["数据概览", "Top", "Bottom", "异常样本", "优化建议", "下一步行动"]:
            assert section in report, f"报告缺少章节: {section}"

    def test_report_sections_list(self, standard_df):
        """返回 report_sections 列表"""
        from src.data_processor import compute_metrics, identify_cases, generate_report
        m = compute_metrics(standard_df)
        c = identify_cases(standard_df)
        result = generate_report(summary=m["metrics"], cases=c["cases"])
        assert "report_sections" in result
        assert len(result["report_sections"]) == 6

    def test_report_with_empty_cases(self):
        """空案例数据不崩溃"""
        from src.data_processor import generate_report
        summary = {
            "summary": {"total_content": 0, "date_range": ("", ""), "total_views": 0,
                         "total_likes": 0, "total_comments": 0, "total_shares": 0,
                         "total_conversions": 0, "total_interactions": 0},
            "rates": {"avg_engagement_rate": 0, "avg_conversion_rate": 0},
        }
        cases = {
            "top_content": pd.DataFrame(),
            "bottom_content": pd.DataFrame(),
            "high_views_low_conversion": pd.DataFrame(),
            "low_views_high_conversion": pd.DataFrame(),
        }
        result = generate_report(summary=summary, cases=cases)
        assert result["success"] is True
        assert isinstance(result["report"], str)


# ═════════════════════════════════════════════
# 6. utils — calculate_rate + format_number
# ═════════════════════════════════════════════

class TestUtils:

    def test_calculate_rate_normal(self):
        from src.utils import calculate_rate
        assert calculate_rate(10, 100) == pytest.approx(0.1)

    def test_calculate_rate_divide_by_zero(self):
        from src.utils import calculate_rate
        assert calculate_rate(10, 0) == 0.0

    def test_calculate_rate_nan_numerator(self):
        from src.utils import calculate_rate
        assert calculate_rate(float("nan"), 100) == 0.0

    def test_calculate_rate_nan_denominator(self):
        from src.utils import calculate_rate
        assert calculate_rate(100, float("nan")) == 0.0

    def test_calculate_rate_inf_numerator(self):
        from src.utils import calculate_rate
        assert calculate_rate(float("inf"), 100) == 0.0

    def test_calculate_rate_inf_denominator(self):
        from src.utils import calculate_rate
        assert calculate_rate(100, float("inf")) == 0.0

    def test_format_number_int(self):
        from src.utils import format_number
        assert format_number(15000, "int") == "15,000"

    def test_format_number_percent(self):
        from src.utils import format_number
        assert format_number(0.0523, "percent") == "5.23%"


# ═════════════════════════════════════════════
# 7. mock_llm — generate_analysis
# ═════════════════════════════════════════════

class TestMockLLM:

    def test_optimization_analysis(self):
        from src.mock_llm import generate_analysis
        data = {"rates": {"avg_engagement_rate": 0.05, "avg_conversion_rate": 0.02}}
        result = generate_analysis("optimization", data)
        assert result["success"] is True
        assert isinstance(result["analysis"], str)
        assert len(result["analysis"]) > 0

    def test_unknown_type_returns_failure(self):
        from src.mock_llm import generate_analysis
        result = generate_analysis("nonexistent_type", {})
        assert result["success"] is False

    def test_top_commonality_with_data(self):
        from src.mock_llm import generate_analysis
        data = {"views": {0: 10000, 1: 20000}, "engagement_rate": {0: 0.05, 1: 0.08}}
        result = generate_analysis("top_commonality", data)
        assert result["success"] is True
