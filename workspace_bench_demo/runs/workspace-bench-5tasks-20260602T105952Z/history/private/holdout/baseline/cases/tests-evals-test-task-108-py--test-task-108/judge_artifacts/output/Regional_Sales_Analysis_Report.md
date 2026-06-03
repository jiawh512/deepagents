# Regional Sales Analysis Report

## 1. Executive Summary

This report analyzes the Superstore sales data across four regions (Central, East, South, West), three product categories (Furniture, Office Supplies, Technology), and three customer segments (Consumer, Corporate, Home Office).

- **Total Orders Analyzed:** 9,994
- **Total Sales:** $2,297,200.86
- **Total Profit:** $286,397.02
- **Product Categories:** Furniture, Office Supplies, Technology
- **Customer Segments:** Consumer, Corporate, Home Office
- **Regions:** Central, East, South, West

---

## 2. Category × Region Cross-Summary

The following table summarizes sales, profit, and number of orders by Category and Region:

| Category | Region | Sales | Profit | Orders |
|----------|--------|-------|--------|--------|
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

---

## 3. Category × Segment Cross-Summary

The following table summarizes sales, profit, and number of orders by Category and Segment:

| Category | Segment | Sales | Profit | Orders |
|----------|---------|-------|--------|--------|
| Furniture | Consumer | $391,049.31 | $6,991.08 | 1,113 |
| Furniture | Corporate | $229,019.79 | $7,584.82 | 646 |
| Furniture | Home Office | $121,930.70 | $3,875.38 | 362 |
| Office Supplies | Consumer | $363,952.14 | $56,330.32 | 3,127 |
| Office Supplies | Corporate | $230,676.46 | $40,227.32 | 1,820 |
| Office Supplies | Home Office | $124,418.43 | $25,933.16 | 1,079 |
| Technology | Consumer | $406,399.90 | $70,797.81 | 951 |
| Technology | Corporate | $246,450.12 | $44,167.00 | 554 |
| Technology | Home Office | $183,304.02 | $30,490.14 | 342 |

---

## 4. Category Profit Margin Analysis

The profit margin is calculated using the formula:

**Profit Margin = Profit ÷ Sales × 100%**

| Category | Sales | Profit | Orders | Profit Margin (%) |
|----------|-------|--------|--------|-------------------|
| Furniture | $741,999.80 | $18,451.27 | 2,121 | 2.49% |
| Office Supplies | $719,047.03 | $122,490.80 | 6,026 | 17.04% |
| Technology | $836,154.03 | $145,454.95 | 1,847 | 17.40% |

### Key Findings:

- **Highest Profit Margin:** Technology, with a profit margin of approximately **17.4%**
- **Lowest Profit Margin:** Furniture, with a profit margin of approximately **2.5%**
- **Office Supplies:** Profit margin of approximately **17.0%**

---

## 5. High Discount Orders Analysis (Discount ≥ 50%)

This section analyzes orders with a discount of 50% or greater to evaluate their impact on profitability.

| Metric | Value |
|--------|-------|
| Total High-Discount Orders | 922 |
| Total Sales (High Discount) | $123,147.28 |
| Total Profit (High Discount) | $-97,065.48 |
| Losing Orders | 922 |
| Loss Rate | 100.0% |

### Analysis:

- All **922** high-discount orders (discount ≥ 50%) resulted in losses.
- The loss rate is **100%**, meaning every single high-discount order was unprofitable.
- The total loss from these orders is **$97,065.48**.
- Compared to the overall profit of **$286,397.02**, these high-discount orders represent a significant drag on profitability.

### Conclusion:

Orders with a discount of ≥50% are **making a loss as a whole**. The aggressive discounting strategy is completely eroding profit margins, and every high-discount transaction is unprofitable. This suggests that discounts at or above 50% are unsustainable and should be carefully reviewed or eliminated to protect overall profitability.

---

## 6. Overall Conclusions

1. **Technology** is the most profitable category with the highest profit margin (~17.4%), while **Furniture** is the least profitable (~2.5%).
2. **Office Supplies** also demonstrates strong profitability with a margin of approximately 17.0%.
3. High-discount orders (≥50%) are entirely unprofitable, with a 100% loss rate across 922 orders, resulting in a total loss of $97,065.48.
4. The West region shows strong sales performance across all categories, while the Central region shows particular weakness in Furniture profitability.
5. Consumer segment represents the largest order volume across all categories.

---

*Report generated from Superstore sales management system data.*
