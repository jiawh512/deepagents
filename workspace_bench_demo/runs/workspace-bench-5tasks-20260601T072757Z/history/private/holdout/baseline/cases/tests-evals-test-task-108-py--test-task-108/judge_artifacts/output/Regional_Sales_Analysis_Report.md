# Regional Sales Analysis Report

## Overview

This report provides a comprehensive analysis of Superstore sales data for the 2017 fiscal year. It combines sales data from **4 regions** (Central, East, South, West), a product catalog of **1862 products** across **3 categories** (Furniture, Office Supplies, Technology), and customer information covering **3 segments** (Consumer, Corporate, Home Office).

**Total dataset**: 9994 order lines, $2,297,200.86 in total sales, $286,397.02 in total profit.

---

## 1. Category x Region Cross Summary

| Category | Region | Total Sales ($) | Total Profit ($) | Number of Orders |
|----------|--------|----------------:|-----------------:|-----------------:|
| Furniture | Central | 163,797.16 | -2,871.05 | 481 |
| Furniture | East | 208,291.20 | 3,046.17 | 601 |
| Furniture | South | 117,298.68 | 6,771.21 | 332 |
| Furniture | West | 252,612.74 | 11,504.95 | 707 |
| Office Supplies | Central | 167,026.42 | 8,879.98 | 1422 |
| Office Supplies | East | 205,516.05 | 41,014.58 | 1712 |
| Office Supplies | South | 125,651.31 | 19,986.39 | 995 |
| Office Supplies | West | 220,853.25 | 52,609.85 | 1897 |
| Technology | Central | 170,416.31 | 33,697.43 | 420 |
| Technology | East | 264,973.98 | 47,462.04 | 535 |
| Technology | South | 148,771.91 | 19,991.83 | 293 |
| Technology | West | 251,991.83 | 44,303.65 | 599 |

### Category Subtotals (across all regions)

| Category | Total Sales ($) | Total Profit ($) | Number of Orders |
|----------|----------------:|-----------------:|-----------------:|
| Furniture | 741,999.80 | 18,451.27 | 2121 |
| Office Supplies | 719,047.03 | 122,490.80 | 6026 |
| Technology | 836,154.03 | 145,454.95 | 1847 |

### Regional Subtotals (across all categories)

| Region | Total Sales ($) | Total Profit ($) | Number of Orders |
|--------|----------------:|-----------------:|-----------------:|
| Central | 501,239.89 | 39,706.36 | 2323 |
| East | 678,781.24 | 91,522.78 | 2848 |
| South | 391,721.90 | 46,749.43 | 1620 |
| West | 725,457.82 | 108,418.45 | 3203 |

---

## 2. Category x Segment Cross Summary

| Category | Segment | Total Sales ($) | Total Profit ($) | Number of Orders |
|----------|---------|----------------:|-----------------:|-----------------:|
| Furniture | Consumer | 391,049.31 | 6,991.08 | 1113 |
| Furniture | Corporate | 229,019.79 | 7,584.82 | 646 |
| Furniture | Home Office | 121,930.70 | 3,875.38 | 362 |
| Office Supplies | Consumer | 363,952.14 | 56,330.32 | 3127 |
| Office Supplies | Corporate | 230,676.46 | 40,227.32 | 1820 |
| Office Supplies | Home Office | 124,418.43 | 25,933.16 | 1079 |
| Technology | Consumer | 406,399.90 | 70,797.81 | 951 |
| Technology | Corporate | 246,450.12 | 44,167.00 | 554 |
| Technology | Home Office | 183,304.02 | 30,490.14 | 342 |

---

## 3. Category Profit Margin Analysis

Profit margin is calculated as: **Profit Margin = Profit / Sales x 100%**

| Category | Total Sales ($) | Total Profit ($) | Number of Orders | Profit Margin |
|----------|----------------:|-----------------:|-----------------:|-------------:|
| Furniture | 741,999.80 | 18,451.27 | 2121 | 2.49% |
| Office Supplies | 719,047.03 | 122,490.80 | 6026 | 17.04% |
| Technology | 836,154.03 | 145,454.95 | 1847 | 17.40% |

### Key Findings - Profit Margins

- **Highest profit margin**: **Technology** with a profit margin of **17.40%**
- **Lowest profit margin**: **Furniture** with a profit margin of **2.49%**
  - Furniture: Lowest margin at 2.49%
  - Office Supplies: Margin of 17.04%
  - Technology: Highest margin at 17.40%

---

## 4. High Discount Orders Analysis (Discount >= 50%)

Orders with a discount of 50% or more were analyzed to determine their profitability.

### Summary of High Discount Orders

| Metric | Value |
|--------|------:|
| Number of Orders with Discount >= 50% | 922 |
| Total Sales from High-Discount Orders | $123,147.28 |
| Total Profit from High-Discount Orders | $-97,065.48 |
| Number of Losing Orders (Profit < 0) | 922 |
| Percentage of Losing Orders | 100.00% |

### Detailed Profit Distribution

| Metric | Value |
|--------|------:|
| Minimum Profit | $-6,599.98 |
| Maximum Profit | $-0.60 |
| Average Profit per Order | $-105.28 |
| Orders with Positive Profit | 0 |
| Orders with Zero Profit | 0 |
| Orders with Negative Profit | 922 |

### Conclusion on High-Discount Orders

**All 922 orders with a discount of >=50% are making a loss.** The total loss from these orders amounts to **$97,065.48**, with **922 out of 922 (100.00%)** orders showing negative profits. This indicates that high discount levels lead to significant losses and should be used with caution in future pricing strategies.

### Comparison with Overall Profit

| | Full Dataset | Discount >= 50% Only |
|---|---|---|
| Total Sales | $2,297,200.86 | $123,147.28 |
| Total Profit | $286,397.02 | $-97,065.48 |
| Profit Margin | 12.47% | -78.82% |

High-discount orders (>=50% discount) represent a significant drain on overall profitability. While they account for a portion of total sales, they consistently generate losses, reducing the company's overall profit margin.

---

## 5. Appendix: Data Sources

- **Sales Data**: Regional Sales Data (Central, East, South, West)
- **Product Catalog**: Product Information catalog with 1862 products
- **Customer Information**: Customer Files with 794 customers
