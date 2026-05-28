"""
工具函数模块
"""

import math
from typing import Union


def calculate_rate(numerator: float, denominator: float) -> float:
    """
    安全计算比率，处理除零、NaN、inf 情况

    Args:
        numerator: 分子
        denominator: 分母

    Returns:
        float: 计算结果，异常时返回 0.0
    """
    # 处理 NaN 输入
    if math.isnan(numerator) or math.isnan(denominator):
        return 0.0

    # 处理除零
    if denominator == 0:
        return 0.0

    result = numerator / denominator

    # 处理结果为 NaN 或 inf
    if math.isnan(result) or math.isinf(result):
        return 0.0

    return result


def format_number(value: Union[int, float], format_type: str) -> str:
    """
    格式化数字用于展示

    Args:
        value: 待格式化的数值
        format_type: 格式类型，可选值: "int", "percent", "float", "wan"

    Returns:
        str: 格式化后的字符串
    """
    if format_type == "int":
        return f"{int(round(value)):,}"
    elif format_type == "percent":
        return f"{value:.2%}"
    elif format_type == "float":
        return f"{value:.2f}"
    elif format_type == "wan":
        if abs(value) >= 10000:
            return f"{value / 10000:.1f}万"
        return f"{int(round(value)):,}"
    else:
        return str(value)
