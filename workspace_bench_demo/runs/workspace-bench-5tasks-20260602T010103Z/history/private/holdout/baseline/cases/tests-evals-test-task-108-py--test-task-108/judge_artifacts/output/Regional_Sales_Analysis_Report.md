# Regional Sales Analysis Report

## Executive Summary

This report provides a comprehensive analysis of Superstore sales data across the company's four regions (Central, East, South, West), three product categories (Furniture, Office Supplies, Technology), and three customer segments (Consumer, Corporate, Home Office). The analysis covers cross-dimensional summarization of sales, profits, and number of orders, category-level profit margin analysis, and a deep dive into the profitability of orders with high discounts (≥50%).

**Key Findings:**
- **Total Orders Analyzed:** 9,994 line items representing 5,009 unique orders
- **Three Product Categories:** Furniture, Office Supplies, Technology
- **Three Customer Segments:** Consumer, Corporate, Home Office
- **Four Regions:** Central, East, South, West
- **Highest Profit Margin Category:** Technology (17.40%)
- **Lowest Profit Margin Category:** Furniture (2.49%)
- **High Discount Orders (≥50%):** All 922 such order lines result in losses (100% loss rate), contributing -$97,065.48 in total losses

---

## Data Overview

The analysis combines data from the following sources:
- **Regional Sales Data:** Sales transactions from Central, East, South, and West regions (9,994 total line items)
- **Product Information:** Product catalog mapping Product IDs to categories and sub-categories
- **Customer Files:** Customer list mapping Customer IDs to segments

---

## 1. Cross-Summary: Category × Region

### Category × Region Summary Table

| Category | Region | Sales ($) | Profit ($) | Number of Orders |
|----------|--------|----------:|----------:|-----------------:|
| Furniture | Central | 163,797.16 | -2,871.05 | 481 |
| Furniture | East | 208,291.20 | 3,046.17 | 601 |
| Furniture | South | 117,298.68 | 6,771.21 | 332 |
| Furniture | West | 252,612.74 | 11,504.95 | 707 |
| **Furniture Subtotal** | | **741,999.78** | **18,451.28** | **2,121** |
| Office Supplies | Central | 167,026.42 | 8,879.98 | 1,422 |
| Office Supplies | East | 205,516.05 | 41,014.58 | 1,712 |
| Office Supplies | South | 125,651.31 | 19,986.39 | 995 |
| Office Supplies | West | 220,853.25 | 52,609.85 | 1,897 |
| **Office Supplies Subtotal** | | **719,047.03** | **122,490.80** | **6,026** |
| Technology | Central | 170,416.31 | 33,697.43 | 420 |
| Technology | East | 264,973.98 | 47,462.04 | 535 |
| Technology | South | 148,771.91 | 19,991.83 | 293 |
| Technology | West | 251,991.83 | 44,303.65 | 599 |
| **Technology Subtotal** | | **836,154.03** | **145,454.95** | **1,847** |
| **Grand Total** | | **2,297,200.84** | **286,397.03** | **9,994** |

**Key Observations:**
- Furniture is the only category with a regional loss, specifically in the **Central region** (-$2,871.05).
- Technology consistently generates the highest profit across all four regions.
- The West region generates the most sales revenue for both Furniture and Office Supplies.
- Office Supplies has the highest order volume (6,026 line items), followed by Furniture (2,121) and Technology (1,847).

---

## 2. Cross-Summary: Category × Segment

### Category × Segment Summary Table

| Category | Segment | Sales ($) | Profit ($) | Number of Orders |
|----------|---------|----------:|----------:|-----------------:|
| Furniture | Consumer | 391,049.31 | 6,991.08 | 1,113 |
| Furniture | Corporate | 229,019.79 | 7,584.82 | 646 |
| Furniture | Home Office | 121,930.70 | 3,875.38 | 362 |
| **Furniture Subtotal** | | **741,999.80** | **18,451.28** | **2,121** |
| Office Supplies | Consumer | 363,952.14 | 56,330.32 | 3,127 |
| Office Supplies | Corporate | 230,676.46 | 40,227.32 | 1,820 |
| Office Supplies | Home Office | 124,418.43 | 25,933.16 | 1,079 |
| **Office Supplies Subtotal** | | **719,047.03** | **122,490.80** | **6,026** |
| Technology | Consumer | 406,399.90 | 70,797.81 | 951 |
| Technology | Corporate | 246,450.12 | 44,167.00 | 554 |
| Technology | Home Office | 183,304.02 | 30,490.14 | 342 |
| **Technology Subtotal** | | **836,154.04** | **145,454.95** | **1,847** |
| **Grand Total** | | **2,297,200.87** | **286,397.03** | **9,994** |

**Key Observations:**
- The **Consumer** segment dominates across all three categories in both sales and order volume.
- Furniture shows relatively weak profits across all segments compared to the other two categories.
- Technology in the Consumer segment shows the highest profit at $70,797.81.
- Office Supplies in the Consumer segment leads in order volume with 3,127 line items.

---

## 3. Category Profit Margin Analysis

> **Calculation Formula:** Profit Margin = Profit ÷ Sales × 100%

### Category-Level Profit Margins

| Category | Total Sales ($) | Total Profit ($) | Profit Margin (%) |
|----------|---------------:|----------------:|------------------:|
| Technology | 836,154.03 | 145,454.95 | **17.40%** |
| Office Supplies | 719,047.03 | 122,490.80 | **17.04%** |
| Furniture | 741,999.80 | 18,451.27 | **2.49%** |
| **Overall** | **2,297,200.86** | **286,397.02** | **12.47%** |

### Findings

1. **Highest Profit Margin — Technology (17.40%):** Technology products deliver the strongest profitability, generating $145,454.95 in profit from $836,154.03 in sales. This category benefits from high-value products with favorable margins.

2. **Lowest Profit Margin — Furniture (2.49%):** Furniture shows alarmingly low profitability despite substantial sales volume ($741,999.80). The profit of only $18,451.27 indicates that many Furniture sales are either heavily discounted or have high costs, leading to margin erosion. The Central region actually loses money on Furniture (-$2,871.05).

3. **Office Supplies (17.04%):** Office Supplies performs nearly as well as Technology, with a strong 17.04% margin on $719,047.03 in sales. This category demonstrates consistent profitability across all regions and segments.

---

## 4. High Discount Order Analysis (Discount ≥ 50%)

### Impact of Deep Discounts on Profitability

| Metric | Value |
|--------|------:|
| Total orders analyzed | 9,994 |
| Order lines with discount ≥ 50% | 922 |
| Discount ≥ 50% orders as % of total | 9.23% |
| Total profit from discount ≥ 50% orders | -$97,065.48 |
| Number of loss-making lines (discount ≥ 50%) | 922 |
| Loss rate among high-discount orders | **100%** |
| Overall company profit | $286,397.02 |
| High-discount losses as % of overall profit | -33.89% |

### Analysis

- **Every single order line with a discount of 50% or higher resulted in a loss.** Out of 922 such order lines, 922 (100%) were unprofitable.

- The total loss from deeply discounted orders is **-$97,065.48**, which erases approximately **33.89%** of the company's total profit of $286,397.02. In other words, if all orders with ≥50% discounts had been eliminated (or priced more appropriately), the company's overall profit could have increased by about one-third.

- **Conclusion: Orders with discounts ≥50% are systematically loss-making across the board.** These deep discount practices are significantly undermining the company's profitability and should be critically reviewed.

### Comparison: High-Discount vs. Overall Profitability

| Group | Order Lines | Total Profit ($) | Avg Profit Per Line ($) |
|-------|------------:|-----------------:|------------------------:|
| All Orders | 9,994 | 286,397.02 | +28.66 |
| Discount ≥ 50% | 922 | -97,065.48 | -105.28 |
| Discount < 50% | 9,072 | 383,462.50 | +42.27 |

The stark contrast between the average profit per line for regular orders (+$42.27) versus deeply discounted orders (-$105.28) demonstrates that high discounts not only eliminate profit but systematically destroy value. The 922 high-discount lines represent just 9.23% of order volume but account for losses equal to roughly one-third of total profits.

---

## 5. Recommendations

1. **Review Furniture Pricing Strategy:** Furniture's 2.49% profit margin (and losses in Central) suggests urgent need for cost control, pricing review, and/or discount policy adjustments in this category.

2. **Cap Discount Levels:** Given that 100% of orders with discounts ≥50% are loss-making, consider implementing a maximum discount cap (e.g., 40%) to prevent value-destroying transactions.

3. **Investigate Central Region Furniture Performance:** The Central region is the only region-category combination showing negative profits. A targeted investigation into pricing, logistics costs, and discount practices in Central is warranted.

4. **Leverage Technology and Office Supplies:** These categories show strong margins (17.40% and 17.04% respectively) and should be prioritized in marketing and sales efforts.

5. **Segment-Specific Strategies:** The Consumer segment contributes the most orders and revenue across all categories. Tailored marketing and loyalty programs for this segment could further boost profitability.

---

*Report generated from Superstore 2015-2018 sales data combined across four regions, product catalog, and customer segmentation files.*
