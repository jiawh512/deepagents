# Regional Sales Analysis Report

## Overview

This report provides a comprehensive analysis of the Superstore's sales data, combining regional sales, product catalog, and customer information. The analysis covers **9,994 order lines** across **3 product categories** (Furniture, Office Supplies, Technology) and **4 regions** (Central, East, South, West), serving **3 customer segments** (Consumer, Corporate, Home Office).

**Total Sales:** $2,297,200.86  
**Total Profit:** $286,397.02

---

## 1. Category × Region Cross Summary

The table below summarizes sales, profit, and order count (number of order lines) across each product category and region combination (12 cross-groupings).

| Category | Region | Sales ($) | Profit ($) | Order Count |
|---|---|---|---|---|
| Furniture | Central | 163,797.16 | -2,871.05 | 481 |
| Furniture | East | 208,291.20 | 3,046.17 | 601 |
| Furniture | South | 117,298.68 | 6,771.21 | 332 |
| Furniture | West | 252,612.74 | 11,504.95 | 707 |
| **Furniture Total** | | **741,999.80** | **18,451.27** | **2,121** |
| Office Supplies | Central | 167,026.42 | 8,879.98 | 1,422 |
| Office Supplies | East | 205,516.05 | 41,014.58 | 1,712 |
| Office Supplies | South | 125,651.31 | 19,986.39 | 995 |
| Office Supplies | West | 220,853.25 | 52,609.85 | 1,897 |
| **Office Supplies Total** | | **719,047.03** | **122,490.80** | **6,026** |
| Technology | Central | 170,416.31 | 33,697.43 | 420 |
| Technology | East | 264,973.98 | 47,462.04 | 535 |
| Technology | South | 148,771.91 | 19,991.83 | 293 |
| Technology | West | 251,991.83 | 44,303.65 | 599 |
| **Technology Total** | | **836,154.03** | **145,454.95** | **1,847** |

**Key Observations by Region:**
- **West** leads in total sales across all three categories and also generates the highest profits across categories.
- **Central** region has the weakest performance — Furniture is loss-making there ($-2,871.05) and profits are lowest for all categories.
- **South** has the smallest sales volume but maintains reasonable profit margins.

---

## 2. Category × Segment Cross Summary

The table below summarizes sales, profit, and order count across each product category and customer segment combination (9 cross-groupings).

| Category | Segment | Sales ($) | Profit ($) | Order Count |
|---|---|---|---|---|
| Furniture | Consumer | 391,049.31 | 6,991.08 | 1,113 |
| Furniture | Corporate | 229,019.79 | 7,584.82 | 646 |
| Furniture | Home Office | 121,930.70 | 3,875.38 | 362 |
| **Furniture Total** | | **741,999.80** | **18,451.27** | **2,121** |
| Office Supplies | Consumer | 363,952.14 | 56,330.32 | 3,127 |
| Office Supplies | Corporate | 230,676.46 | 40,227.32 | 1,820 |
| Office Supplies | Home Office | 124,418.43 | 25,933.16 | 1,079 |
| **Office Supplies Total** | | **719,047.03** | **122,490.80** | **6,026** |
| Technology | Consumer | 406,399.90 | 70,797.81 | 951 |
| Technology | Corporate | 246,450.12 | 44,167.00 | 554 |
| Technology | Home Office | 183,304.02 | 30,490.14 | 342 |
| **Technology Total** | | **836,154.03** | **145,454.95** | **1,847** |

**Key Observations by Segment:**
- **Consumer** segment is the largest across all categories, contributing the most sales and profits.
- **Corporate** segment is the second-largest, while **Home Office** is the smallest but still profitable.
- All segments are profitable across all categories.

---

## 3. Category Profit Margin Analysis

Profit margin is calculated as: **Profit Margin = (Profit ÷ Sales) × 100%**

| Category | Sales ($) | Profit ($) | Profit Margin |
|---|---|---|---|
| Furniture | 741,999.80 | 18,451.27 | **2.49%** |
| Office Supplies | 719,047.03 | 122,490.80 | **17.04%** |
| Technology | 836,154.03 | 145,454.95 | **17.40%** |

### Highest Profit Margin: **Technology (17.40%)**
Technology products generate the highest profit margin among the three categories. With total sales of $836,154.03 and profit of $145,454.95, Technology consistently delivers strong returns across all regions and segments.

### Lowest Profit Margin: **Furniture (2.49%)**
Furniture has the lowest profit margin at only 2.49%. With $741,999.80 in sales but only $18,451.27 in profit, Furniture's thin margins are a concern — especially in the Central region where it operates at a loss ($-2,871.05).

Office Supplies falls in between, with a strong margin of **17.04%**, nearly on par with Technology.

---

## 4. High Discount Order Analysis (Discount ≥ 50%)

Orders with a discount of 50% or more were analyzed to determine their impact on profitability.

| Metric | Value |
|---|---|
| Total Order Lines (Discount ≥ 50%) | 922 |
| Unique Orders | 729 |
| Total Sales | $123,147.28 |
| Total Profit | **-$97,065.48** |
| Losing Order Lines (Profit < 0) | 922 |
| Profitable Order Lines (Profit ≥ 0) | 0 |
| Loss Rate | **100.00%** |

### Key Findings:

1. **Every single order line** with a discount of 50% or higher resulted in a **loss** — 100% of the 922 order lines had negative profits.
2. The total loss from high-discount orders is **-$97,065.48**, which represents a significant drag on overall profits.
3. While total company profit is $286,397.02 (across 9,994 order lines), the high-discount orders alone incurred $97,065.48 in losses — accounting for approximately **33.9% of the total profit being eroded by these deeply discounted orders**.
4. Without these loss-making high-discount orders, the company's overall profit would be **$383,462.50** ($286,397.02 + $97,065.48).

### Conclusion on High Discount Orders:
**Orders with a discount ≥ 50% are unequivocally making losses.** The data shows zero profitable order lines in this cohort, with a combined loss of nearly $100,000. This strongly suggests that discount levels at or above 50% are unsustainable and should be eliminated or strictly controlled to prevent further profit erosion.

---

## 5. Summary of Recommendations

1. **Review Furniture pricing strategy** — Furniture's thin 2.49% margin (especially losses in Central) needs urgent attention. Consider cost reduction or price adjustments.
2. **Eliminate discounts ≥ 50%** — These discounts are 100% loss-making and erode over a third of total profits. Implement a strict discount ceiling.
3. **Focus on Technology and Office Supplies** — Both categories generate healthy margins (~17%) and should be prioritized for growth.
4. **Investigate Central region issues** — Central underperforms across categories, particularly Furniture which operates at a loss there.

---

*Report generated by Regional Sales Analysis System*
