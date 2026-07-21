---
name: skill-信用利差数据库
description: 信用利差全景跟踪——11个视角覆盖核心利差、曲线结构、供给策略
layer: database
theme: 信用利差
view_count: 11
data_source_agnostic: true
knowledge_base: knowledge/
templates: templates/
data_contract: data_contract.yaml
dependencies: [wind-mcp-skill, ifind-finance-data, akshare-data]
---

# 信用利差数据库

> 11个视角：中短票矩阵 → 城投 → 二永 → 品种比价 → 行业 → 期限 → 等级 → 一级 → 长端 → 二永供给 → ETF。

---

## 触发条件

"信用利差" / "AAA利差" / "城投利差" / "行业利差" / "二永债利差" / 周报组装器调用信用债板块

---

## 视角清单

| # | 视角 | 核心指标 | 频率 |
|---|------|---------|------|
| 1 | 信用利差总表（中短期票据） | AAA/AA+/AA/AA- × 1Y/3Y/5Y 利差 + 分位数 | 周度 |
| 2 | 城投债信用利差 | 各省城投利差中位数 + 分位数 | 周度 |
| 3 | 二永债信用利差 | 二级资本债/永续债 vs 国开债 + 永续溢价 | 周度 |
| 4 | 品种利差 | 二级-普信 / 永续-二级 / TLAC / 美元债 | 周度 |
| 5 | 行业利差 | 28个申万行业 × 3档评级 | 月度 |
| 6 | 期限利差 | 5Y-1Y / 10Y-1Y / 30Y-10Y | 周度 |
| 7 | 等级利差 | AAA-AA+ / AA+-AA / AA-AA- | 周度 |
| 8 | 一级发行利率 | 发行利率 vs 二级估值 + 发行量 | 周度 |
| 9 | 长端信用债性价比 | 10Y/30Y vs 国债 vs 资金成本 | 周度 |
| 10 | 二永债供给跟踪 | 发行/到期/净融资 + 取消发行 | 周度 |
| 11 | 信用债ETF | 份额/资金流/折溢价 | 周度 |

---

## 核心公式

```
信用利差 CS = Y_credit(同评级同期限) - Y_国开债(同期限)
期限利差 TS = Y_long - Y_short
等级利差 RS = Y_lower_rating - Y_higher_rating
品种利差 PS = Y_typeA - Y_typeB
历史分位数 = Count(CS_history <= CS_now) / Count(CS_history) × 100%
```

---

## 输出形态

| 形态 | 用途 |
|------|------|
| 表格 | 利差矩阵（周报/看板） |
| 图表 | 利差走势/热力图（周报/看板） |
| 文字点评 | 结构化解读（周报） |
| 回测序列 | 历史利差序列（回测引擎） |
