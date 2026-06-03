# Regional Sales Analysis Report

## 1. Overview

This report provides a comprehensive cross-summarization of the Superstore sales data for the year 2017. The analysis combines sales data from four regions (Central, East, South, West), product catalog information (3 categories: Furniture, Office Supplies, Technology), and customer segmentation data (3 segments: Consumer, Corporate, Home Office).

**Data Scope:**

- **Total Orders (line items):** 9,994
- **Product Categories:** Furniture, Office Supplies, Technology
- **Customer Segments:** Consumer, Corporate, Home Office
- **Regions:** Central, East, South, West

**Overall Performance:**

| Metric | Value |
|--------|-------|
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Overall Profit Margin | 12.47% |

> **Profit Margin Formula (used throughout this report):** Profit Margin = Profit ÷ Sales × 100%

---

## 2. Category × Region Cross-Summary

The table below presents sales, profit, and number of orders (line items) summarized across the two dimensions of product category and region. This covers all 12 cross-groupings (3 Categories × 4 Regions).

| Category | Region | Sales ($) | Profit ($) | Number of Orders |
|----------|--------|-----------|------------|------------------|
| Furniture | Central | 163,797.16 | -2,871.05 | 481 |
| Furniture | East | 208,291.20 | 3,046.17 | 601 |
| Furniture | South | 117,298.68 | 6,771.21 | 332 |
| Furniture | West | 252,612.74 | 11,504.95 | 707 |
| Office Supplies | Central | 167,026.42 | 8,879.98 | 1,422 |
| Office Supplies | East | 205,516.05 | 41,014.58 | 1,712 |
| Office Supplies | South | 125,651.31 | 19,986.39 | 995 |
| Office Supplies | West | 220,853.25 | 52,609.85 | 1,897 |
| Technology | Central | 170,416.31 | 33,697.43 | 420 |
| Technology | East | 264,973.98 | 47,462.04 | 535 |
| Technology | South | 148,771.91 | 19,991.83 | 293 |
| Technology | West | 251,991.83 | 44,303.65 | 599 |

**Key Observations:**

- **Furniture in Central** is the only category×region combination operating at a loss (-$2,871.05 profit on $163,797.16 in sales).
- **Technology in West** has 599 orders with $251,991.83 in total sales.
- Office Supplies in West generates both the highest profit ($52,609.85) and the highest number of orders (1,897).

---

## 3. Category × Segment Cross-Summary

The table below presents sales, profit, and number of orders (line items) summarized across the two dimensions of product category and customer segment. This covers all 9 cross-groupings (3 Categories × 3 Segments).

| Category | Segment | Sales ($) | Profit ($) | Number of Orders |
|----------|---------|-----------|------------|------------------|
| Furniture | Consumer | 391,049.31 | 6,991.08 | 1,113 |
| Furniture | Corporate | 229,019.79 | 7,584.82 | 646 |
| Furniture | Home Office | 121,930.70 | 3,875.38 | 362 |
| Office Supplies | Consumer | 363,952.14 | 56,330.32 | 3,127 |
| Office Supplies | Corporate | 230,676.46 | 40,227.32 | 1,820 |
| Office Supplies | Home Office | 124,418.43 | 25,933.16 | 1,079 |
| Technology | Consumer | 406,399.90 | 70,797.81 | 951 |
| Technology | Corporate | 246,450.12 | 44,167.00 | 554 |
| Technology | Home Office | 183,304.02 | 30,490.14 | 342 |

**Key Observations:**

- **Technology in Consumer** achieves the highest profit ($70,797.81) with 951 orders.
- Furniture across all three segments shows the weakest profit performance.
- Consumer segment dominates in order volume across all three categories.

---

## 4. Category Profit Margin Analysis

The following table and analysis identify the categories with the highest and lowest profit margins.

| Category | Total Sales ($) | Total Profit ($) | Number of Orders | Profit Margin |
|----------|-----------------|------------------|------------------|---------------|
| Furniture | 741,999.80 | 18,451.27 | 2,121 | **2.49%** |
| Office Supplies | 719,047.03 | 122,490.80 | 6,026 | 17.04% |
| Technology | 836,154.03 | 145,454.95 | 1,847 | **17.40%** |

### 4.1 Highest Profit Margin: **Technology** — 17.40%

Technology is the top-performing category with a profit margin of approximately 17.4%. It generates the highest total sales ($836,154.03) and the highest absolute profit ($145,454.95), while sustaining only 1,847 orders — making it the most efficient category in terms of profit per order.

### 4.2 Lowest Profit Margin: **Furniture** — 2.49%

Furniture has the lowest profit margin at approximately 2.5%. Despite generating $741,999.80 in sales (more than Office Supplies), its total profit is only $18,451.27. The Central region's Furniture segment is particularly problematic, operating at a net loss of -$2,871.05, which significantly depresses the category's overall margin.

### 4.3 Office Supplies — 17.04%

Office Supplies maintains a healthy margin of approximately 17.0%, driven by the highest order volume (6,026 orders, representing 60.3% of all orders) and consistent profitability across all regions and segments.

---

## 5. High Discount Orders Analysis (Discount ≥ 50%)

### 5.1 Summary Statistics

| Metric | Value |
|--------|-------|
| Total orders (line items) with discount ≥ 50% | 922 |
| Unique Order IDs with discount ≥ 50% | 729 |
| Total Sales (high-discount orders) | $123,147.28 |
| Total Profit (high-discount orders) | **-$97,065.48** |
| Number of losing line items | 922 |
| Percentage of line items that are losses | **100%** |

### 5.2 Analysis

**Every single one of the 922 line items (100%) with discounts of 50% or higher resulted in a net loss.** The combined loss across these high-discount orders totals -$97,065.48.

To put this in perspective:

- The overall company profit across all 9,994 line items is $286,397.02.
- These 922 high-discount line items (9.2% of all line items) wiped out $97,065.48 in profit.
- Without these high-discount orders, total company profit would have been approximately $383,462.50 — meaning high discounts destroyed roughly **25.3% of potential profits**.

### 5.3 Conclusion

**Orders with a discount of ≥50% are uniformly unprofitable, and are making a loss as a whole.** All 922 line items in this category resulted in losses, with a 100% loss rate. This strongly indicates that the current deep-discount policy is unsustainable. Recommendations:

1. **Cap maximum discount rates** below 50% or implement tiered approval workflows for deep discounts.
2. **Establish minimum margin thresholds** that must be met before any discount is applied.
3. **Review product cost structures** to ensure that even discounted items can maintain positive contribution margins.
4. **Monitor discount profitability** on a regular basis and flag high-discount orders for management review.

---

## 6. Overall Conclusions

1. **Technology** is the strongest category with a 17.40% profit margin and the highest absolute profit ($145,454.95).
2. **Furniture** significantly underperforms with only a 2.49% margin; the Central region operates at a loss and requires immediate attention.
3. **Office Supplies** is a steady mid-performer at 17.04% margin, driven by high volume (60.3% of all orders).
4. **High-discount orders (≥50%) are 100% unprofitable**, all 922 line items showed losses totaling -$97,065.48, representing a critical profit leakage that demands urgent policy reform.
