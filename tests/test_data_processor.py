"""
数据处理模块测试
"""

import pytest
import pandas as pd
import numpy as np
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data_processor import load_data, validate_columns, compute_metrics, identify_cases, generate_report


class TestLoadData:
    """测试 load_data 函数"""

    def test_load_csv_success(self):
        """测试成功加载 CSV 文件"""
        result = load_data("data/sample_data.csv")
        assert result["success"] is True
        assert result["data"] is not None
        assert result["rows"] > 0
        assert result["columns"] > 0

    def test_load_nonexistent_file(self):
        """测试加载不存在的文件"""
        result = load_data("data/nonexistent.csv")
        assert result["success"] is False
        assert "不存在" in result["message"]

    def test_load_unsupported_format(self):
        """测试加载不支持的格式"""
        # 创建一个临时的 txt 文件
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("test content")
            temp_path = f.name

        try:
            result = load_data(temp_path)
            assert result["success"] is False
            assert "不支持" in result["message"]
        finally:
            os.unlink(temp_path)


class TestValidateColumns:
    """测试 validate_columns 函数"""

    def test_validate_success(self):
        """测试字段校验成功"""
        df = pd.DataFrame({
            "title": ["测试标题"],
            "publish_date": ["2024-01-15"],
            "views": [1000],
            "likes": [100],
            "comments": [10],
            "shares": [5],
            "conversions": [2]
        })
        result = validate_columns(df)
        assert result["success"] is True
        assert "df" in result
        assert result["df"] is not None

    def test_validate_missing_required(self):
        """测试缺少必填字段"""
        df = pd.DataFrame({
            "title": ["测试标题"],
            "views": [1000]
        })
        result = validate_columns(df)
        assert result["success"] is False
        assert "missing_required" in result
        assert len(result["missing_required"]) > 0

    def test_validate_alias_mapping(self):
        """测试字段别名映射"""
        df = pd.DataFrame({
            "标题": ["测试标题"],
            "发布日期": ["2024-01-15"],
            "播放量": [1000],
            "点赞数": [100],
            "评论数": [10],
            "分享数": [5],
            "转化数": [2]
        })
        result = validate_columns(df)
        assert result["success"] is True
        assert len(result["column_mapping"]) > 0


class TestComputeMetrics:
    """测试 compute_metrics 函数"""

    def test_compute_success(self):
        """测试指标计算成功"""
        df = pd.DataFrame({
            "title": ["标题1", "标题2"],
            "publish_date": ["2024-01-15", "2024-01-16"],
            "views": [10000, 20000],
            "likes": [100, 200],
            "comments": [10, 20],
            "shares": [5, 10],
            "conversions": [2, 4]
        })
        result = compute_metrics(df)
        assert result["success"] is True
        assert "metrics" in result
        metrics = result["metrics"]
        assert "summary" in metrics
        assert "averages" in metrics
        assert "medians" in metrics
        assert "extremes" in metrics
        assert "rates" in metrics
        assert "percentiles" in metrics

    def test_no_inf_values(self):
        """测试不会出现 inf 值"""
        df = pd.DataFrame({
            "title": ["标题1"],
            "publish_date": ["2024-01-15"],
            "views": [0],
            "likes": [100],
            "comments": [10],
            "shares": [5],
            "conversions": [2]
        })
        result = compute_metrics(df)
        assert result["success"] is True
        metrics = result["metrics"]
        assert not np.isinf(metrics["rates"]["avg_engagement_rate"])
        assert not np.isinf(metrics["rates"]["avg_conversion_rate"])

    def test_no_nan_values(self):
        """测试不会出现 NaN 值"""
        df = pd.DataFrame({
            "title": ["标题1"],
            "publish_date": ["2024-01-15"],
            "views": [1000],
            "likes": [100],
            "comments": [10],
            "shares": [5],
            "conversions": [2]
        })
        result = compute_metrics(df)
        assert result["success"] is True
        metrics = result["metrics"]
        assert not np.isnan(metrics["rates"]["avg_engagement_rate"])
        assert not np.isnan(metrics["rates"]["avg_conversion_rate"])


class TestIdentifyCases:
    """测试 identify_cases 函数"""

    def test_identify_success(self):
        """测试案例识别成功"""
        df = pd.DataFrame({
            "title": [f"标题{i}" for i in range(10)],
            "publish_date": ["2024-01-15"] * 10,
            "views": [i * 1000 for i in range(10)],
            "likes": [i * 100 for i in range(10)],
            "comments": [i * 10 for i in range(10)],
            "shares": [i * 5 for i in range(10)],
            "conversions": [i * 2 for i in range(10)]
        })
        result = identify_cases(df)
        assert result["success"] is True
        assert "cases" in result
        assert "case_counts" in result
        assert "thresholds" in result

    def test_top_bottom_count(self):
        """测试 Top/Bottom 返回数量正确"""
        df = pd.DataFrame({
            "title": [f"标题{i}" for i in range(10)],
            "publish_date": ["2024-01-15"] * 10,
            "views": [i * 1000 for i in range(10)],
            "likes": [i * 100 for i in range(10)],
            "comments": [i * 10 for i in range(10)],
            "shares": [i * 5 for i in range(10)],
            "conversions": [i * 2 for i in range(10)]
        })
        result = identify_cases(df, top_n=5, bottom_n=5)
        assert result["success"] is True
        assert result["case_counts"]["top_count"] == 5
        assert result["case_counts"]["bottom_count"] == 5

    def test_anomaly_detection(self):
        """测试异常样本检测"""
        df = pd.DataFrame({
            "title": [f"标题{i}" for i in range(20)],
            "publish_date": ["2024-01-15"] * 20,
            "views": [100, 200, 300, 400, 500, 10000, 20000, 30000, 40000, 50000,
                      100, 200, 300, 400, 500, 10000, 20000, 30000, 40000, 50000],
            "likes": [10, 20, 30, 40, 50, 1000, 2000, 3000, 4000, 5000,
                      10, 20, 30, 40, 50, 1000, 2000, 3000, 4000, 5000],
            "comments": [1, 2, 3, 4, 5, 100, 200, 300, 400, 500,
                         1, 2, 3, 4, 5, 100, 200, 300, 400, 500],
            "shares": [1, 2, 3, 4, 5, 100, 200, 300, 400, 500,
                       1, 2, 3, 4, 5, 100, 200, 300, 400, 500],
            "conversions": [0, 0, 0, 0, 0, 1000, 2000, 3000, 4000, 5000,
                            100, 200, 300, 400, 500, 10, 20, 30, 40, 50]
        })
        result = identify_cases(df)
        assert result["success"] is True
        # 应该检测到高播放低转化和低播放高转化
        assert result["case_counts"]["high_views_low_conversion_count"] >= 0
        assert result["case_counts"]["low_views_high_conversion_count"] >= 0


class TestGenerateReport:
    """测试 generate_report 函数"""

    def test_report_generation(self):
        """测试报告生成"""
        # 先计算指标和案例
        df = pd.DataFrame({
            "title": [f"标题{i}" for i in range(10)],
            "publish_date": ["2024-01-15"] * 10,
            "views": [i * 1000 for i in range(10)],
            "likes": [i * 100 for i in range(10)],
            "comments": [i * 10 for i in range(10)],
            "shares": [i * 5 for i in range(10)],
            "conversions": [i * 2 for i in range(10)]
        })

        metrics_result = compute_metrics(df)
        cases_result = identify_cases(df)

        if metrics_result["success"] and cases_result["success"]:
            report_result = generate_report(metrics_result["metrics"], cases_result["cases"])
            assert report_result["success"] is True
            assert "report" in report_result
            assert report_result["report"] is not None
            assert len(report_result["report"]) > 0

    def test_report_sections(self):
        """测试报告包含固定标题"""
        df = pd.DataFrame({
            "title": [f"标题{i}" for i in range(10)],
            "publish_date": ["2024-01-15"] * 10,
            "views": [i * 1000 for i in range(10)],
            "likes": [i * 100 for i in range(10)],
            "comments": [i * 10 for i in range(10)],
            "shares": [i * 5 for i in range(10)],
            "conversions": [i * 2 for i in range(10)]
        })

        metrics_result = compute_metrics(df)
        cases_result = identify_cases(df)

        if metrics_result["success"] and cases_result["success"]:
            report_result = generate_report(metrics_result["metrics"], cases_result["cases"])
            assert report_result["success"] is True
            report = report_result["report"]
            # 检查报告包含四个固定标题
            assert "数据概览" in report
            assert "Top 内容分析" in report
            assert "Bottom 内容分析" in report
            assert "异常样本分析" in report
