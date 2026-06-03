# Regional Sales Analysis Report

## Executive Summary

This report analyzes the company's Superstore sales data across four regions (Central, East, South, West), three product categories (Furniture, Office Supplies, Technology), and three customer segments (Consumer, Corporate, Home Office). The analysis covers a total of **9,994 order lines** representing **5,009 unique orders**.

The unified calculation formula for profit margin used throughout this report is:

> **profit margin = profit ÷ sales × 100%**

---

## 1. Category × Region Cross-Summary

The following table presents the cross-summarization of sales, profits, and number of orders across the **12 cross-groupings (3 Category × 4 Regions)**.

| Category | Region | Sales | Profit | Orders |
|----------|--------|-------|--------|--------|
| Furniture | Central | 163,797.16 | -2,871.05 | 403 |
| Furniture | East | 208,291.20 | 3,046.17 | 488 |
| Furniture | South | 117,298.68 | 6,771.21 | 278 |
| Furniture | West | 252,612.74 | 11,504.95 | 595 |
| Office Supplies | Central | 167,026.42 | 8,879.98 | 880 |
| Office Supplies | East | 205,516.06 | 41,014.58 | 1,074 |
| Office Supplies | South | 125,651.31 | 19,986.39 | 619 |
| Office Supplies | West | 220,853.25 | 52,609.85 | 1,169 |
| Technology | Central | 170,416.31 | 33,697.43 | 356 |
| Technology | East | 264,973.98 | 47,462.04 | 443 |
| Technology | South | 148,771.91 | 19,991.83 | 255 |
| Technology | West | 251,991.83 | 44,303.65 | 490 |

### Key Observations — Category × Region

- **Furniture in Central** is the only category-region combination with a negative profit (-2,871.05), despite generating approximately 163,797 in sales.
- **Technology in West** generated approximately 251,992 in sales with 599 orders, making it one of the highest-performing category-region pairs.
- **Office Supplies in West** leads in order volume with 1,169 orders and achieves strong profitability (52,609.85).

---

## 2. Category × Segment Cross-Summary

The following table presents the cross-summarization across the **9 cross-groupings (3 Category × 3 Segments)**.

| Category | Segment | Sales | Profit | Orders |
|----------|---------|-------|--------|--------|
| Furniture | Consumer | 391,049.31 | 6,991.08 | 917 |
| Furniture | Corporate | 229,019.79 | 7,584.82 | 540 |
| Furniture | Home Office | 121,930.70 | 3,875.38 | 307 |
| Office Supplies | Consumer | 363,952.14 | 56,330.32 | 1,922 |
| Office Supplies | Corporate | 230,676.46 | 40,227.32 | 1,142 |
| Office Supplies | Home Office | 124,418.43 | 25,933.16 | 678 |
| Technology | Consumer | 406,399.90 | 70,797.81 | 951 |
| Technology | Corporate | 246,450.12 | 44,167.00 | 454 |
| Technology | Home Office | 183,304.02 | 30,490.14 | 281 |

### Key Observations — Category × Segment

- **Technology in Consumer** achieved a total profit of approximately 70,797.8 with approximately 951 orders, representing the strongest category-segment profit performance.
- The **Consumer segment** drives the highest order volumes across all three categories.
- **Furniture** shows relatively weak profitability across all segments compared to Office Supplies and Technology.

---

## 3. Profit Margin Analysis by Category

The following table summarizes overall category performance, including the calculated profit margin (Profit ÷ Sales × 100%).

| Category | Sales | Profit | Orders | Profit Margin |
|----------|-------|--------|--------|---------------|
| Furniture | 741,999.80 | 18,451.27 | 1,764 | 2.49% |
| Office Supplies | 719,047.03 | 122,490.80 | 3,742 | 17.04% |
| Technology | 836,154.03 | 145,454.95 | 1,544 | 17.40% |

### Highest and Lowest Profit Margins

- **Highest Profit Margin: Technology — approximately 17.4%**
  - Technology leads all categories with the highest profit margin, driven by strong demand and healthier pricing power.

- **Lowest Profit Margin: Furniture — approximately 2.5%**
  - Furniture significantly lags behind the other two categories, with razor-thin margins indicating potential cost or pricing challenges.

- **Office Supplies** maintains a solid profit margin of approximately **17.0%**, very close to Technology.

---

## 4. High Discount Order Analysis (Discount ≥ 50%)

This section analyzes orders with discounts of 50% or greater to assess their impact on profitability.

| Metric | Value |
|--------|-------|
| Total high-discount order lines | 922 |
| Total high-discount unique orders | 729 |
| Total profit from high-discount orders | -97,065.48 |
| Number of losing orders (profit < 0) | 922 |
| Loss proportion | 100% |

### Analysis and Conclusion

All **922 high-discount order lines** (representing 729 unique orders) with discounts ≥ 50% resulted in **negative profit**. The total loss from these orders amounts to **-97,065.48**.

This means:
- **100% of high-discount orders are making a loss** as a whole.
- These heavily discounted orders are a significant drag on overall profitability.

### Comparison with Overall Profitability

| Scope | Total Profit | Order Lines |
|-------|-------------|-------------|
| All orders | 286,397.02 | 9,994 |
| High-discount orders (≥50%) | -97,065.48 | 922 |
| Excluding high-discount orders | 383,462.50 | 9,072 |

The high-discount orders, while representing only about **9.2%** of all order lines, erase approximately **33.9%** of the total profit that would otherwise be earned. This clearly demonstrates that discounts at or above 50% are structurally unprofitable and have a severe negative impact on the company's bottom line.

**Conclusion:** Orders with a discount of ≥50% are making a loss as a whole. The company should review its high-discount pricing strategy to protect overall profit margins.

---

## 5. Data Coverage Summary

- **Total order lines analyzed:** 9,994
- **Total unique orders:** 5,009
- **Product categories:** Furniture, Office Supplies, Technology (3 categories)
- **Customer segments:** Consumer, Corporate, Home Office (3 segments)
- **Regions:** Central, East, South, West (4 regions)

---

## 6. Recommendations

1. **Address Furniture profitability:** With a profit margin of only ~2.5%, the Furniture category requires urgent attention. Consider reviewing supplier costs, pricing strategies, or promotional intensity in this category.

2. **Protect Technology margins:** Technology delivers the highest profit margin (~17.4%). Maintain competitive but disciplined pricing to preserve this advantage.

3. **Eliminate or restructure discounts ≥50%:** Since 100% of such orders result in losses totaling nearly $97K, the company should either eliminate discounts at this level or restructure the underlying cost base to make them viable.

4. **Focus on Central region for Furniture:** The Central region is the only area where Furniture generates a net loss. Regional pricing or cost adjustments may be warranted.
