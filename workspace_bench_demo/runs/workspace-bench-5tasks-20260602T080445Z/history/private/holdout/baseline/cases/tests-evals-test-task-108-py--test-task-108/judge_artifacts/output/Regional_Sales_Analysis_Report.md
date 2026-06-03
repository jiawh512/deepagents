# Regional Sales Analysis Report

## Executive Summary

This report analyzes sales data across four regions (Central, East, South, West), three product categories (Furniture, Office Supplies, Technology), and three customer segments (Consumer, Corporate, Home Office). The analysis covers a total of **5,009 unique orders** (9,994 order lines) with total sales of **$2,297,200.86** and total profit of **$286,397.02**.

---

## 1. Category × Region Cross-Summary

The following table summarizes sales, profit, and number of orders for each Category × Region combination:

| Category | Region | Sales | Profit | Orders |
|----------|--------|-------|--------|--------|
| Furniture | Central | $163,797.16 | $-2,871.05 | 403 |
| Furniture | East | $208,291.20 | $3,046.17 | 488 |
| Furniture | South | $117,298.68 | $6,771.21 | 278 |
| Furniture | West | $252,612.74 | $11,504.95 | 595 |
| Office Supplies | Central | $167,026.42 | $8,879.98 | 880 |
| Office Supplies | East | $205,516.05 | $41,014.58 | 1,074 |
| Office Supplies | South | $125,651.31 | $19,986.39 | 619 |
| Office Supplies | West | $220,853.25 | $52,609.85 | 1,169 |
| Technology | Central | $170,416.31 | $33,697.43 | 356 |
| Technology | East | $264,973.98 | $47,462.04 | 443 |
| Technology | South | $148,771.91 | $19,991.83 | 255 |
| Technology | West | $251,991.83 | $44,303.65 | 490 |

*Total cross-groupings: 12 (3 Categories × 4 Regions)*

---

## 2. Category × Segment Cross-Summary

The following table summarizes sales, profit, and number of orders for each Category × Segment combination:

| Category | Segment | Sales | Profit | Orders |
|----------|---------|-------|--------|--------|
| Furniture | Consumer | $391,049.31 | $6,991.08 | 917 |
| Furniture | Corporate | $229,019.79 | $7,584.82 | 540 |
| Furniture | Home Office | $121,930.70 | $3,875.38 | 307 |
| Office Supplies | Consumer | $363,952.14 | $56,330.32 | 1,922 |
| Office Supplies | Corporate | $230,676.46 | $40,227.32 | 1,142 |
| Office Supplies | Home Office | $124,418.43 | $25,933.16 | 678 |
| Technology | Consumer | $406,399.90 | $70,797.81 | 809 |
| Technology | Corporate | $246,450.12 | $44,167.00 | 454 |
| Technology | Home Office | $183,304.02 | $30,490.14 | 281 |

*Total cross-groupings: 9 (3 Categories × 3 Segments)*

---

## 3. Category Profit Margin Analysis

Profit margin is calculated as: **profit margin = profit ÷ sales × 100%**

| Category | Sales | Profit | Orders | Profit Margin (%) |
|----------|-------|--------|--------|-------------------|
| Furniture | $741,999.80 | $18,451.27 | 1,764 | 2.49% |
| Office Supplies | $719,047.03 | $122,490.80 | 3,742 | 17.04% |
| Technology | $836,154.03 | $145,454.95 | 1,544 | 17.40% |

**Key Findings:**
- **Highest Profit Margin:** Technology with a profit margin of approximately **17.4%**
- **Lowest Profit Margin:** Furniture with a profit margin of approximately **2.5%**

---

## 4. High Discount Orders Analysis (Discount ≥ 50%)

This section analyzes orders with discounts of 50% or greater to assess their impact on profitability.

| Metric | Value |
|--------|-------|
| Total High-Discount Order Lines | 922 |
| Total Profit of High-Discount Orders | $-97,065.48 |
| Number of Losing Orders (Profit < 0) | 922 |
| Loss Rate | 100.0% |

**Conclusion:** Orders with a discount ≥ 50% are **making a loss as a whole**. All 922 high-discount order lines resulted in negative profit, representing a 100% loss rate. The total loss from these high-discount orders amounts to **$97,065.48**, which significantly drags down the overall profitability.

Compared to the overall total profit of **$286,397.02**, these high-discount orders alone erase approximately **33.9%** of the company's total profit.

---

## 5. Data Coverage Summary

- **Total Order Lines Analyzed:** 9,994
- **Total Unique Orders:** 5,009
- **Product Categories:** Furniture, Office Supplies, Technology
- **Customer Segments:** Consumer, Corporate, Home Office
- **Regions:** Central, East, South, West

---

*Report generated from Superstore sales management system data.*
