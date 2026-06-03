# Regional Sales Analysis Report

## 1. Data Overview

This report combines sales data from four regions (East, Central, South, West), the product catalog (1,863 products across 3 categories), and customer information (793 customers across 3 segments).

| Data Source | Description |
|---|---|
| Regional Sales Data | East (2,847 orders), Central (2,322 orders), South (1,619 orders), West (3,202 orders) |
| Product Catalog | 1,863 products in Furniture, Office Supplies, and Technology |
| Customer Profiles | 793 customers in Consumer, Corporate, and Home Office segments |

**Total Orders Analyzed: 9,994 line items**

---

## 2. Category × Region Cross-Summary

| Category | Region | Sales ($) | Profit ($) | Order Count | Profit Margin |
|---|---|---|---|---|---|
| Furniture | Central | 163,797.16 | -2,871.05 | 403 | -1.75% |
| Furniture | East | 208,291.20 | 3,046.17 | 488 | 1.46% |
| Furniture | South | 117,298.68 | 6,771.21 | 278 | 5.77% |
| Furniture | West | 252,612.74 | 11,504.95 | 595 | 4.55% |
| **Furniture Total** | | **741,999.78** | **18,451.27** | **1,764** | **2.49%** |
| Office Supplies | Central | 167,026.42 | 8,879.98 | 880 | 5.32% |
| Office Supplies | East | 205,516.05 | 41,014.58 | 1,074 | 19.96% |
| Office Supplies | South | 125,651.31 | 19,986.39 | 619 | 15.91% |
| Office Supplies | West | 220,853.25 | 52,609.85 | 1,169 | 23.82% |
| **Office Supplies Total** | | **719,047.03** | **122,490.80** | **3,742** | **17.04%** |
| Technology | Central | 170,416.31 | 33,697.43 | 356 | 19.77% |
| Technology | East | 264,973.98 | 47,462.04 | 443 | 17.91% |
| Technology | South | 148,771.91 | 19,991.83 | 255 | 13.44% |
| Technology | West | 251,991.83 | 44,303.65 | 490 | 17.58% |
| **Technology Total** | | **836,154.03** | **145,454.95** | **1,544** | **17.40%** |
| **Grand Total** | | **2,297,200.84** | **286,397.02** | **7,050** | **12.47%** |

### Key Observations:
- **Furniture in Central region** is the only category-region combination operating at a **loss** (-1.75% profit margin)
- **Office Supplies in West** has the highest profit margin (23.82%) among all category-region combinations
- **Technology in Central** also shows strong performance with a 19.77% profit margin
- **Furniture overall** has the lowest profit margins across all regions, barely breaking even

---

## 3. Category × Segment Cross-Summary

| Category | Segment | Sales ($) | Profit ($) | Order Count | Profit Margin |
|---|---|---|---|---|---|
| Furniture | Consumer | 391,049.31 | 6,991.08 | 917 | 1.79% |
| Furniture | Corporate | 229,019.79 | 7,584.82 | 540 | 3.31% |
| Furniture | Home Office | 121,930.70 | 3,875.38 | 307 | 3.18% |
| **Furniture Total** | | **741,999.80** | **18,451.28** | **1,764** | **2.49%** |
| Office Supplies | Consumer | 363,952.14 | 56,330.32 | 1,922 | 15.48% |
| Office Supplies | Corporate | 230,676.46 | 40,227.32 | 1,142 | 17.44% |
| Office Supplies | Home Office | 124,418.43 | 25,933.16 | 678 | 20.84% |
| **Office Supplies Total** | | **719,047.03** | **122,490.80** | **3,742** | **17.04%** |
| Technology | Consumer | 406,399.90 | 70,797.81 | 809 | 17.42% |
| Technology | Corporate | 246,450.12 | 44,167.00 | 454 | 17.92% |
| Technology | Home Office | 183,304.02 | 30,490.14 | 281 | 16.63% |
| **Technology Total** | | **836,154.04** | **145,454.95** | **1,544** | **17.40%** |

### Key Observations:
- **Furniture × Consumer** has the lowest profit margin (1.79%) — the worst performing segment-category combination
- **Office Supplies × Home Office** has the highest profit margin (20.84%) among all segment-category combinations
- **Technology** maintains strong margins (16–18%) consistently across all segments
- **Consumer segment** generates the most sales volume but doesn't always yield the highest margins

---

## 4. Highest & Lowest Profit Margin Categories

| Rank | Category | Profit Margin | Total Sales ($) | Total Profit ($) |
|---|---|---|---|---|
| 🥇 **Highest** | **Technology** | **17.40%** | 836,154.03 | 145,454.95 |
| 2nd | Office Supplies | 17.04% | 719,047.03 | 122,490.80 |
| 🥇 **Lowest** | **Furniture** | **2.49%** | 741,999.80 | 18,451.28 |

> **Highest Profit Margin: Technology (17.40%)** — Technology products generate the highest return on sales, driven by high-value electronics, phones, and accessories.
>
> **Lowest Profit Margin: Furniture (2.49%)** — Furniture barely breaks even, possibly due to high shipping costs, bulk discounting, and lower margins on large items. The Central region even operates at a loss for furniture.

---

## 5. High Discount Orders Analysis (Discount ≥ 50%)

### Overview

Orders with a discount of 50% or more were analyzed to determine their profitability impact.

| Metric | Value |
|---|---|
| **Total Line Items** | 922 |
| **Unique Orders** | 729 |
| **Total Sales** | $123,147.28 |
| **Total Profit** | **-$97,065.48** |
| **Items at a Loss** | 922 (100%) |
| **Items at a Gain** | 0 (0%) |

### Profit/Loss Status: **NET LOSS**

> **CONCLUSION: Orders with discounts ≥ 50% result in a significant NET LOSS of $97,065.48. Every single high-discount order item resulted in a loss, with no profitable items found.**

### Breakdown by Category

| Category | Line Items | Sales ($) | Profit ($) | Avg Loss per Item ($) |
|---|---|---|---|---|
| Furniture | 207 | 30,087.55 | -22,710.79 | -109.71 |
| Office Supplies | 680 | 39,523.15 | -47,140.14 | -69.32 |
| Technology | 35 | 53,536.58 | -27,214.55 | -777.56 |

> **Technology** items have the highest average loss per item due to their higher base prices — a 50%+ discount on expensive electronics creates massive losses per unit.

### Analysis

1. **Every single high-discount order results in a loss** — No profitable orders were found at ≥50% discount.
2. **Office Supplies** account for the highest number of high-discount order lines (680 out of 922), suggesting aggressive discounting in this category.
3. **Technology items** have the largest per-item losses due to higher product costs.
4. The total loss of $97,065.48 represents **33.9% of the total profit** from all other orders — meaning high discounts are significantly eroding overall profitability.

**Recommendation:** Implement stricter discount limits, especially for Technology and Furniture categories, and review the discounting policy to set a maximum discount threshold well below 50%.

---

## 6. Appendix: Regional Totals

| Region | Total Sales ($) | Total Profit ($) | Total Orders | Profit Margin |
|---|---|---|---|---|
| Central | 501,239.89 | 39,706.36 | 1,639 | 7.92% |
| East | 678,781.23 | 91,522.79 | 2,005 | 13.48% |
| South | 391,721.90 | 46,749.43 | 1,152 | 11.93% |
| West | 725,457.82 | 108,418.45 | 2,254 | 14.94% |
| **Total** | **2,297,200.84** | **286,397.02** | **7,050** | **12.47%** |

> **Best Performing Region: West** — Highest total sales ($725.5K) and highest profit margin (14.94%)
>
> **Worst Performing Region: Central** — Lowest profit margin (7.92%)
