"""
Mock LLM 模块 - 生成模拟 AI 分析文本
"""

from typing import Dict, Any


def generate_analysis(analysis_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
    """
    根据分析类型和数据生成模拟的 AI 分析文本。

    Args:
        analysis_type: 分析类型
        data: 分析所需数据

    Returns:
        dict: {"success": bool, "analysis": str, "message": str}
    """
    try:
        if analysis_type == "top_commonality":
            analysis = _analyze_top_commonality(data)
        elif analysis_type == "bottom_problem":
            analysis = _analyze_bottom_problem(data)
        elif analysis_type == "high_view_low_conv":
            analysis = _analyze_high_view_low_conv(data)
        elif analysis_type == "low_view_high_conv":
            analysis = _analyze_low_view_high_conv(data)
        elif analysis_type == "optimization":
            analysis = _analyze_optimization(data)
        else:
            return {"success": False, "analysis": "", "message": f"未知的分析类型：{analysis_type}"}

        return {"success": True, "analysis": analysis, "message": "分析生成完成"}

    except Exception as e:
        return {"success": False, "analysis": "", "message": f"分析生成失败：{str(e)}"}


def _analyze_top_commonality(data: Dict[str, Any]) -> str:
    """分析 Top 内容的共性特征"""
    # 从数据中提取信息
    views_list = list(data.get("views", {}).values()) if isinstance(data.get("views"), dict) else []
    engagement_list = list(data.get("engagement_rate", {}).values()) if isinstance(data.get("engagement_rate"), dict) else []

    if not views_list:
        return "Top 内容普遍具有较高的播放量和互动率，建议复制其成功要素。"

    avg_views = sum(views_list) / len(views_list) if views_list else 0
    avg_engagement = sum(engagement_list) / len(engagement_list) if engagement_list else 0

    if avg_views > 20000:
        return f"Top 内容平均播放量达到 {avg_views:,.0f}，互动率 {avg_engagement:.2%}，内容质量优秀，建议重点学习其标题和内容结构。"
    elif avg_views > 10000:
        return f"Top 内容平均播放量 {avg_views:,.0f}，互动率 {avg_engagement:.2%}，表现良好，可作为内容创作的参考标杆。"
    else:
        return f"Top 内容平均播放量 {avg_views:,.0f}，互动率 {avg_engagement:.2%}，建议优化内容选题和发布时机。"


def _analyze_bottom_problem(data: Dict[str, Any]) -> str:
    """分析 Bottom 内容的问题"""
    views_list = list(data.get("views", {}).values()) if isinstance(data.get("views"), dict) else []
    engagement_list = list(data.get("engagement_rate", {}).values()) if isinstance(data.get("engagement_rate"), dict) else []

    if not views_list:
        return "Bottom 内容播放量较低，建议分析其选题、标题和发布时间等因素。"

    avg_views = sum(views_list) / len(views_list) if views_list else 0
    avg_engagement = sum(engagement_list) / len(engagement_list) if engagement_list else 0

    if avg_views < 5000:
        return f"Bottom 内容平均播放量仅 {avg_views:,.0f}，互动率 {avg_engagement:.2%}，可能存在选题不吸引人或标题不够吸引点击的问题。"
    elif avg_views < 10000:
        return f"Bottom 内容平均播放量 {avg_views:,.0f}，互动率 {avg_engagement:.2%}，建议优化内容开头和互动引导。"
    else:
        return f"Bottom 内容平均播放量 {avg_views:,.0f}，互动率 {avg_engagement:.2%}，内容有一定曝光但互动不足，需加强互动设计。"


def _analyze_high_view_low_conv(data: Dict[str, Any]) -> str:
    """分析高播放低转化的原因"""
    views_list = list(data.get("views", {}).values()) if isinstance(data.get("views"), dict) else []
    conv_list = list(data.get("conversion_rate", {}).values()) if isinstance(data.get("conversion_rate"), dict) else []

    if not views_list:
        return "高播放量内容转化率较低，建议优化转化路径和 CTA 设计。"

    avg_views = sum(views_list) / len(views_list) if views_list else 0
    avg_conv = sum(conv_list) / len(conv_list) if conv_list else 0

    if avg_conv < 0.05:
        return f"这些内容平均播放量 {avg_views:,.0f} 但转化率仅 {avg_conv:.2%}，可能原因：1）内容与产品关联度不够；2）CTA 不明显；3）落地页体验差。"
    else:
        return f"这些内容平均播放量 {avg_views:,.0f}，转化率 {avg_conv:.2%}，曝光充足但转化有提升空间，建议优化转化引导。"


def _analyze_low_view_high_conv(data: Dict[str, Any]) -> str:
    """分析低播放高转化的可复制点"""
    views_list = list(data.get("views", {}).values()) if isinstance(data.get("views"), dict) else []
    conv_list = list(data.get("conversion_rate", {}).values()) if isinstance(data.get("conversion_rate"), dict) else []

    if not views_list:
        return "低播放量内容转化率较高，说明内容质量好，建议增加投放放量。"

    avg_views = sum(views_list) / len(views_list) if views_list else 0
    avg_conv = sum(conv_list) / len(conv_list) if conv_list else 0

    if avg_conv > 0.1:
        return f"这些内容平均播放量 {avg_views:,.0f} 但转化率高达 {avg_conv:.2%}，可复制点：1）内容精准触达目标用户；2）转化路径清晰；3）建议增加投放预算。"
    else:
        return f"这些内容平均播放量 {avg_views:,.0f}，转化率 {avg_conv:.2%}，内容转化效率较高，建议分析其选题和表达方式，用于指导其他内容创作。"


def _analyze_optimization(data: Dict[str, Any]) -> str:
    """生成优化建议"""
    rates = data.get("rates", {})
    avg_engagement = rates.get("avg_engagement_rate", 0)
    avg_conversion = rates.get("avg_conversion_rate", 0)

    suggestions = []

    if avg_engagement < 0.1:
        suggestions.append("1. **提升互动率**：优化内容开头，增加互动引导（提问、投票等），设置有争议性的话题引发讨论")
    elif avg_engagement < 0.15:
        suggestions.append("1. **保持互动水平**：继续优化互动设计，可尝试更多互动形式（抽奖、打卡等）")
    else:
        suggestions.append("1. **互动率优秀**：保持当前互动策略，可作为其他内容的参考")

    if avg_conversion < 0.05:
        suggestions.append("2. **优化转化路径**：简化转化步骤，优化 CTA 设计，确保落地页与内容高度相关")
    elif avg_conversion < 0.1:
        suggestions.append("2. **提升转化率**：A/B 测试不同的 CTA 文案和位置，优化落地页加载速度")
    else:
        suggestions.append("2. **转化率良好**：保持当前转化策略，可适当放量测试")

    suggestions.append("3. **内容策略**：优先复制 Top 内容的成功要素，减少 Bottom 内容的问题模式")
    suggestions.append("4. **测试计划**：每周至少发布 3-5 条内容，保持稳定的更新频率")

    return "\n".join(suggestions)
