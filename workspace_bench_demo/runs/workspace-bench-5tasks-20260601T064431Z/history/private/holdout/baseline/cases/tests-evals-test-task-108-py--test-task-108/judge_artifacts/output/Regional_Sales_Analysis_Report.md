# Regional Sales Analysis Report

## Overview

This report provides a comprehensive analysis of Superstore sales data, combining regional sales data with product and customer information. The analysis covers 9994 total orders across three product categories (Furniture, Office Supplies, Technology), four regions (Central, East, South, West), and three customer segments (Consumer, Corporate, Home Office).

---

## 1. Data Description

- **Data Source**: Regional Sales Data (Central, East, South, West)
- **Product Information**: Product Catalog (1,863 products)
- **Customer Information**: Customer List (3 customer segments)
- **Total Orders Analyzed**: 9994
- **Total Sales**: $2,297,200.86
- **Total Profit**: $286,397.02

---

## 2. Cross-Summary: Category × Region

### Sales by Category and Region

| Category | Central ($) | East ($) | South ($) | West ($) |
|----------|------------|---------|----------|---------|
| Furniture | 163,797.16 | 208,291.20 | 117,298.68 | 252,612.74 |
| Office Supplies | 167,026.42 | 205,516.05 | 125,651.31 | 220,853.25 |
| Technology | 170,416.31 | 264,973.98 | 148,771.91 | 251,991.83 |

### Profit by Category and Region

| Category | Central ($) | East ($) | South ($) | West ($) |
|----------|------------|---------|----------|---------|
| Furniture | -2,871.05 | 3,046.17 | 6,771.21 | 11,504.95 |
| Office Supplies | 8,879.98 | 41,014.58 | 19,986.39 | 52,609.85 |
| Technology | 33,697.43 | 47,462.04 | 19,991.83 | 44,303.65 |

### Number of Orders by Category and Region

| Category | Central | East | South | West |
|----------|---------|------|-------|------|
| Furniture | 481 | 601 | 332 | 707 |
| Office Supplies | 1422 | 1712 | 995 | 1897 |
| Technology | 420 | 535 | 293 | 599 |

---

## 3. Cross-Summary: Category × Segment

### Sales by Category and Segment

| Category | Consumer ($) | Corporate ($) | Home Office ($) |
|----------|-------------|--------------|----------------|
| Furniture | 391,049.31 | 229,019.79 | 121,930.70 |
| Office Supplies | 363,952.14 | 230,676.46 | 124,418.43 |
| Technology | 406,399.90 | 246,450.12 | 183,304.02 |

### Profit by Category and Segment

| Category | Consumer ($) | Corporate ($) | Home Office ($) |
|----------|-------------|--------------|----------------|
| Furniture | 6,991.08 | 7,584.82 | 3,875.38 |
| Office Supplies | 56,330.32 | 40,227.32 | 25,933.16 |
| Technology | 70,797.81 | 44,167.00 | 30,490.14 |

### Number of Orders by Category and Segment

| Category | Consumer | Corporate | Home Office |
|----------|----------|-----------|-------------|
| Furniture | 1113 | 646 | 362 |
| Office Supplies | 3127 | 1820 | 1079 |
| Technology | 951 | 554 | 342 |

---

## 4. Category Profit Margin Analysis

**Profit Margin Formula**: Profit Margin = (Profit / Sales) × 100%

| Category | Total Sales ($) | Total Profit ($) | Number of Orders | Profit Margin |
|----------|----------------|-----------------|-----------------|--------------|
| Furniture | 741,999.80 | 18,451.27 | 2121 | 2.49% |
| Office Supplies | 719,047.03 | 122,490.80 | 6026 | 17.04% |
| Technology | 836,154.03 | 145,454.95 | 1847 | 17.40% |

### Key Findings:

- **Highest Profit Margin**: **Technology** with a profit margin of **17.40%**
- **Lowest Profit Margin**: **Furniture** with a profit margin of **2.49%**
- **Office Supplies** shows a profit margin of **17.04%**

The profit margin ranking across categories is:
1. **Technology** — 17.40%
2. **Office Supplies** — 17.04%
3. **Furniture** — 2.49%

---

## 5. Analysis of Orders with Discount ≥ 50%

| Metric | Value |
|--------|-------|
| Total Orders with Discount ≥ 50% | 922 |
| Total Sales | $123,147.28 |
| Total Profit | $-97,065.48 |
| Number of Losing Orders (Profit < 0) | 922 |
| Percentage of Losing Orders | 100.0% |

### Key Conclusions:

- **All orders with a discount of 50% or higher are losing money.** Every single one of the 922 orders with discounts ≥ 50% resulted in a negative profit.
- The total loss from high-discount orders is **$97,065.48**.
- **High-discount orders as a whole are generating losses.** This represents a critical issue in the discount strategy, particularly for the Furniture and Office Supplies categories where deep discounts lead to significant negative margins.

### Comparison: Overall vs. High-Discount Orders

| Metric | Overall | Discount ≥ 50% |
|--------|---------|---------------|
| Total Profit | $286,397.02 | $-97,065.48 |
| Profit per Order | $28.66 | $-105.28 |

The data clearly demonstrates that offering discounts ≥ 50% is **not sustainable** — it consistently erodes profitability and results in 100% loss rates across all categories and regions.

---

## 6. Overall Summary

The Superstore's total sales amount to **$2,297,200.86**, with a total profit of **$286,397.02** across 9994 orders. Technology is the most profitable category, while Furniture has the lowest profit margins. Orders with heavy discounts (≥50%) are consistently unprofitable and require immediate pricing strategy review.
