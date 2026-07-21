# 信用利差图表模板（示例）
# 实际运行时由 chart skill 调用，此处展示逻辑结构

"""
输入：DataFrame，列 = [日期, 评级, 期限, 利差, 分位数]
输出：PNG/SVG（3x DPI，手机端可读）

图表类型：
1. 利差矩阵热力图（评级×期限，颜色=分位数）
2. 利差走势图（多线，按评级分色）
3. 利差变动柱状图（周环比 bp）
"""

# 伪代码示意
def plot_spread_heatmap(df, output_path):
    """评级×期限 利差热力图"""
    # pivot: index=评级, columns=期限, values=利差
    # 颜色映射: 分位数 0-100% → 绿-黄-红
    # 标注: 每格显示 "利差bp (分位%)"
    pass

def plot_spread_trend(df, output_path):
    """利差走势折线图"""
    # x=日期, y=利差bp
    # 多线: AAA/AA+/AA/AA-
    # 阴影: 中性区间
    pass

def plot_spread_change_bar(df, output_path):
    """周环比变动柱状图"""
    # x=评级×期限, y=变动bp
    # 正=走阔(红), 负=收窄(绿)
    pass
