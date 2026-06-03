# Regional Sales Analysis Report

## 1. Data Overview

- **Total Orders (line items):** 9,994
- **Product Categories:** Furniture, Office Supplies, Technology
- **Regions:** Central, East, South, West
- **Customer Segments:** Consumer, Corporate, Home Office

### 1.1 Profit Margin Definition

Throughout this report, profit margin is calculated as:

> **Profit Margin = Profit ÷ Sales × 100%**

## 2. Category × Region Cross-Summary

| Category | Region | Sales (USD) | Profit (USD) | Number of Orders |
|----------|--------|-------------|--------------|------------------|
| Furniture | Central | $163,797.16 | $-2,871.05 | 481 |
| Furniture | East | $208,291.20 | $3,046.17 | 601 |
| Furniture | South | $117,298.68 | $6,771.21 | 332 |
| Furniture | West | $252,612.74 | $11,504.95 | 707 |
| Office Supplies | Central | $167,026.42 | $8,879.98 | 1,422 |
| Office Supplies | East | $205,516.05 | $41,014.58 | 1,712 |
| Office Supplies | South | $125,651.31 | $19,986.39 | 995 |
| Office Supplies | West | $220,853.25 | $52,609.85 | 1,897 |
| Technology | Central | $170,416.31 | $33,697.43 | 420 |
| Technology | East | $264,973.98 | $47,462.04 | 535 |
| Technology | South | $148,771.91 | $19,991.83 | 293 |
| Technology | West | $251,991.83 | $44,303.65 | 599 |

## 3. Category × Segment Cross-Summary

| Category | Segment | Sales (USD) | Profit (USD) | Number of Orders |
|----------|---------|-------------|--------------|------------------|
| Furniture | Consumer | $391,049.31 | $6,991.08 | 1,113 |
| Furniture | Corporate | $229,019.79 | $7,584.82 | 646 |
| Furniture | Home Office | $121,930.70 | $3,875.38 | 362 |
| Office Supplies | Consumer | $363,952.14 | $56,330.32 | 3,127 |
| Office Supplies | Corporate | $230,676.46 | $40,227.32 | 1,820 |
| Office Supplies | Home Office | $124,418.43 | $25,933.16 | 1,079 |
| Technology | Consumer | $406,399.90 | $70,797.81 | 951 |
| Technology | Corporate | $246,450.12 | $44,167.00 | 554 |
| Technology | Home Office | $183,304.02 | $30,490.14 | 342 |

## 4. Category Profit Margin Analysis

| Category | Total Sales (USD) | Total Profit (USD) | Profit Margin |
|----------|------------------|-------------------|--------------|
| Furniture | $741,999.80 | $18,451.27 | 2.49% |
| Office Supplies | $719,047.03 | $122,490.80 | 17.04% |
| Technology | $836,154.03 | $145,454.95 | 17.40% |

- **Highest profit margin:** **Technology** with **17.40%**
- **Lowest profit margin:** **Furniture** with **2.49%**

## 5. High Discount Order Analysis (Discount ≥ 50%)

- **Total line items with discount ≥ 50%:** 922
- **Total unique orders with discount ≥ 50%:** 729
- **Total Sales from high-discount items:** $123,147.28
- **Total Profit from high-discount items:** $-97,065.48
- **Profit Margin of high-discount items:** -78.82%
- **Loss-making line items (negative profit):** 922 / 922 (100.00%)

**Conclusion: Orders with a discount of ≥50% are making a loss overall.** The total profit from these orders is negative ($-97,065.48), with a profit margin of -78.82%. All 922 out of 922 line items (100.0%) are loss-making, confirming that heavy discounts lead to significant losses.

### 5.1 Comparison with Overall Profit Performance

| Metric | Overall | Discount ≥ 50% | Impact |
|--------|---------|---------------|--------|
| Sales (USD) | $2,297,200.86 | $123,147.28 | 5.4% of total |
| Profit (USD) | $286,397.02 | $-97,065.48 | — |
| Profit Margin | 12.47% | -78.82% | High discounts drag down overall margin |
| Line Items | 9,994 | 922 | 9.2% of total |

The high-discount orders (922 line items, 9.2% of total) generate a total profit of $-97,065.48 with a margin of -78.82%, compared to the overall profit margin of 12.47%. This clearly demonstrates that excessive discounting (≥50%) has a severe negative impact on overall profitability.
