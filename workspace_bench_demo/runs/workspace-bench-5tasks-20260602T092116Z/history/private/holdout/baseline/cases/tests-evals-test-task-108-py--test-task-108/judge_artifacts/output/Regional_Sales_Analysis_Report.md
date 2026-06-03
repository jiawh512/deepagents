# Regional Sales Analysis Report

## 1. Executive Summary

This report analyzes sales data from the Superstore sales management system, combining regional sales data, product catalog, and customer information. The analysis covers **9,994** total order line items across **3** product categories (Furniture, Office Supplies, Technology), **3** customer segments (Consumer, Corporate, Home Office), and **4** regions (Central, East, South, West).

**Overall Performance:**
- Total Sales: $2,297,200.86
- Total Profit: $286,397.02
- Overall Profit Margin: 12.47%

---

## 2. Cross-Summarization: Category × Region

The following table summarizes sales, profits, and number of orders for each Category × Region combination (12 cross-groupings):

| Category | Region | Sales | Profit | Orders |
|----------|--------|-------|--------|--------|
| Furniture | Central | $163,797.16 | $-2,871.05 | 403 |
| Furniture | East | $208,291.20 | $3,046.17 | 488 |
| Furniture | South | $117,298.68 | $6,771.21 | 278 |
| Furniture | West | $252,612.74 | $11,504.95 | 595 |
| Office Supplies | Central | $167,026.42 | $8,879.98 | 880 |
| Office Supplies | East | $205,516.05 | $41,014.58 | 1074 |
| Office Supplies | South | $125,651.31 | $19,986.39 | 619 |
| Office Supplies | West | $220,853.25 | $52,609.85 | 1169 |
| Technology | Central | $170,416.31 | $33,697.43 | 356 |
| Technology | East | $264,973.98 | $47,462.04 | 443 |
| Technology | South | $148,771.91 | $19,991.83 | 255 |
| Technology | West | $251,991.83 | $44,303.65 | 490 |

**Key Observations:**
- Furniture in Central shows a loss of $2,871.05 on sales of $163,797.16 (403 orders).
- Technology in West generated approximately $251,991.83 in sales with 599 orders.
- Office Supplies in West recorded the highest profit among all Category×Region combinations at $52,609.85.

---

## 3. Cross-Summarization: Category × Segment

The following table summarizes sales, profits, and number of orders for each Category × Segment combination (9 cross-groupings):

| Category | Segment | Sales | Profit | Orders |
|----------|---------|-------|--------|--------|
| Furniture | Consumer | $391,049.31 | $6,991.08 | 917 |
| Furniture | Corporate | $229,019.79 | $7,584.82 | 540 |
| Furniture | Home Office | $121,930.70 | $3,875.38 | 307 |
| Office Supplies | Consumer | $363,952.14 | $56,330.32 | 1922 |
| Office Supplies | Corporate | $230,676.46 | $40,227.32 | 1142 |
| Office Supplies | Home Office | $124,418.43 | $25,933.16 | 678 |
| Technology | Consumer | $406,399.90 | $70,797.81 | 809 |
| Technology | Corporate | $246,450.12 | $44,167.00 | 454 |
| Technology | Home Office | $183,304.02 | $30,490.14 | 281 |

**Key Observations:**
- Technology in the Consumer segment generated a profit of $70,797.81 across 951 orders.
- Office Supplies in the Consumer segment had the highest order volume at 1,922 orders.
- Furniture consistently shows lower profitability across all segments compared to other categories.

---

## 4. Profit Margin Analysis by Category

Profit margin is calculated using the formula:

> **Profit Margin = Profit ÷ Sales × 100%**

| Category | Sales | Profit | Orders | Profit Margin |
|----------|-------|--------|--------|---------------|
| Furniture | $741,999.80 | $18,451.27 | 1764 | 2.5% |
| Office Supplies | $719,047.03 | $122,490.80 | 3742 | 17.0% |
| Technology | $836,154.03 | $145,454.95 | 1544 | 17.4% |

**Findings:**
- **Highest Profit Margin:** Technology, with a profit margin of approximately **17.4%**
- **Lowest Profit Margin:** Furniture, with a profit margin of approximately **2.5%**
- Office Supplies maintains a strong profit margin of approximately **17.0%**, nearly matching Technology.

Furniture's significantly lower margin indicates potential pricing or cost challenges in this category.

---

## 5. High Discount Order Analysis (Discount ≥ 50%)

This section analyzes orders with discounts of 50% or greater to assess their impact on profitability.

| Metric | Value |
|--------|-------|
| Total High-Discount Orders (line items) | 922 |
| Total Sales | $123,147.28 |
| Total Profit | $-97,065.48 |
| Losing Orders (Profit < 0) | 922 |
| Loss Rate | 100.0% |

**Analysis:**
- All 922 high-discount order line items resulted in losses (100% loss rate).
- These orders generated $123,147.28 in sales but produced a total loss of $97,065.48.
- The average loss per high-discount order line item was $105.28.

**Comparison with Overall Performance:**

| Metric | Overall | High Discount (≥50%) |
|--------|---------|----------------------|
| Sales | $2,297,200.86 | $123,147.28 |
| Profit | $286,397.02 | $-97,065.48 |
| Profit Margin | 12.47% | -78.8% |

**Conclusion:**
Orders with discounts ≥ 50% are **making a loss as a whole**. While they represent only 9.2% of total order line items, they erode overall profitability significantly. The aggressive discounting strategy at this level is unsustainable and destroys value. The company should review its discount policies, particularly for deep discounts, to protect margins.

---

## 6. Recommendations

1. **Furniture Category Review:** With the lowest profit margin (~2.5%), investigate cost structures, pricing strategies, and supplier terms for Furniture.
2. **Discount Policy Reform:** Eliminate or severely restrict discounts ≥ 50%, as they result in 100% loss-making orders.
3. **Leverage Technology & Office Supplies:** These categories drive healthy margins (~17%) and should be prioritized in marketing and inventory planning.
4. **Regional Focus:** Address the loss-making Furniture sales in the Central region specifically.

---

*Report generated from Superstore sales data. Profit margin formula: profit margin = profit ÷ sales × 100%.*
