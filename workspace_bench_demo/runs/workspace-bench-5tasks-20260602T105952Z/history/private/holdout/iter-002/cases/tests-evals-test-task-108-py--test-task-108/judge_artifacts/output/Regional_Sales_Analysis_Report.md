# Regional Sales Analysis Report

## Executive Summary

This report analyzes the Superstore sales data across four regions (Central, East, South, West), three product categories (Furniture, Office Supplies, Technology), and three customer segments (Consumer, Corporate, Home Office). The analysis covers a total of **9,994 order line items** representing **5,009 unique orders**, with total sales of **$2,297,200.86** and total profit of **$286,397.02**.

The profit margin formula used throughout this report is:

> **Profit Margin = Profit ÷ Sales × 100%**

---

## 1. Category × Region Cross-Summary

The following table presents the cross-summarization of sales, profit, and number of orders across the three product categories and four regions (12 cross-groupings):

| Category | Region | Sales | Profit | Orders |
|----------|--------|-------|--------|--------|
| Furniture | Central | $163,797.16 | -$2,871.05 | 403 |
| Furniture | East | $208,291.20 | $3,046.17 | 488 |
| Furniture | South | $117,298.68 | $6,771.21 | 278 |
| Furniture | West | $252,612.74 | $11,504.95 | 595 |
| Office Supplies | Central | $167,026.42 | $8,879.98 | 880 |
| Office Supplies | East | $205,516.06 | $41,014.58 | 1,074 |
| Office Supplies | South | $125,651.31 | $19,986.39 | 619 |
| Office Supplies | West | $220,853.25 | $52,609.85 | 1,169 |
| Technology | Central | $170,416.31 | $33,697.43 | 356 |
| Technology | East | $264,973.98 | $47,462.04 | 443 |
| Technology | South | $148,771.91 | $19,991.83 | 255 |
| Technology | West | $251,991.83 | $44,303.65 | 490 |

### Key Observations — Category × Region

- **Furniture in Central** is the only category-region combination showing a loss, with a profit of **-$2,871.05** on sales of **$163,797.16**.
- **Office Supplies in West** generates the highest profit among all category-region pairs at **$52,609.85**.
- **Technology in East** records the highest sales at **$264,973.98**.
- **Technology in West** has approximately **599 orders** with sales around **$251,992**.

---

## 2. Category × Segment Cross-Summary

The following table presents the cross-summarization of sales, profit, and number of orders across the three product categories and three customer segments (9 cross-groupings):

| Category | Segment | Sales | Profit | Orders |
|----------|---------|-------|--------|--------|
| Furniture | Consumer | $391,049.31 | $6,991.08 | 917 |
| Furniture | Corporate | $229,019.79 | $7,584.82 | 540 |
| Furniture | Home Office | $121,930.70 | $3,875.38 | 307 |
| Office Supplies | Consumer | $363,952.14 | $56,330.32 | 1,922 |
| Office Supplies | Corporate | $230,676.46 | $40,227.32 | 1,142 |
| Office Supplies | Home Office | $124,418.43 | $25,933.16 | 678 |
| Technology | Consumer | $406,399.90 | $70,797.81 | 951 |
| Technology | Corporate | $246,450.12 | $44,167.00 | 454 |
| Technology | Home Office | $183,304.02 | $30,490.14 | 281 |

### Key Observations — Category × Segment

- The **Consumer** segment is the largest contributor across all categories, representing the highest sales and order volumes.
- **Technology in Consumer** yields a profit of approximately **$70,797.80** with around **951 orders**.
- **Office Supplies in Consumer** has the highest order count at **1,922 orders**.
- **Furniture** shows relatively low profit margins across all segments despite significant sales volumes.

---

## 3. Category Profit Margin Analysis

The following table summarizes overall sales, profit, order counts, and profit margins by category:

| Category | Sales | Profit | Orders | Profit Margin |
|----------|-------|--------|--------|---------------|
| Furniture | $741,999.80 | $18,451.27 | 1,764 | 2.49% |
| Office Supplies | $719,047.03 | $122,490.80 | 3,742 | 17.04% |
| Technology | $836,154.03 | $145,454.95 | 1,544 | 17.40% |

### Highest and Lowest Profit Margins

- **Highest Profit Margin: Technology — 17.40%**
  - Technology leads in profitability efficiency, generating approximately **17.4 cents** of profit for every dollar of sales.

- **Lowest Profit Margin: Furniture — 2.49%**
  - Furniture is the least profitable category, with a margin of approximately **2.5%**, indicating significant cost pressures or pricing challenges.

- **Office Supplies — 17.04%**
  - Office Supplies performs nearly as well as Technology, with a profit margin of approximately **17.0%**.

### Insights

The profit margin gap between Furniture and the other two categories is substantial. While Furniture generates comparable sales volumes, its profit contribution is disproportionately low. This suggests a need for strategic review of Furniture pricing, discounting policies, or cost structures.

---

## 4. High Discount (≥ 50%) Order Profitability Analysis

### Overview

Orders with discounts of **50% or higher** represent a critical area of concern. The following analysis examines whether these heavily discounted orders are profitable or loss-making.

| Metric | Value |
|--------|-------|
| Total high discount order line items | 922 |
| Unique high discount orders | 729 |
| Total high discount sales | $123,147.28 |
| Total high discount profit | -$97,065.48 |
| Losing order line items | 922 |
| Loss rate | 100.0% |

### Key Findings

- **Every high-discount order line item (922 out of 922) is unprofitable.**
- The total loss from orders with discounts ≥ 50% amounts to **$97,065.48**.
- These 922 line items represent **9.2%** of all order line items but contribute a **negative profit** that significantly drags down overall profitability.

### Impact on Overall Profitability

| Metric | All Orders | High Discount (≥50%) | Excluding High Discount |
|--------|-----------|----------------------|------------------------|
| Sales | $2,297,200.86 | $123,147.28 | $2,174,053.58 |
| Profit | $286,397.02 | -$97,065.48 | $383,462.50 |
| Records | 9,994 | 922 | 9,072 |

- Without the high-discount orders, total profit would increase from **$286,397.02** to **$383,462.50** — an improvement of **33.9%**.
- High-discount orders erode approximately **33.9%** of potential total profit.

### Conclusion on High Discount Orders

**Orders with discounts ≥ 50% are making a loss as a whole.** Every single high-discount line item analyzed resulted in a negative profit, representing a 100% loss rate. This indicates that the current discounting strategy at or above the 50% threshold is fundamentally unsustainable and is severely damaging overall profitability. Management should urgently review discount authorization policies and consider stricter controls on deep discounting.

---

## 5. Summary and Recommendations

### Data Coverage

- **Total order line items analyzed:** 9,994
- **Unique orders:** 5,009
- **Product categories:** Furniture, Office Supplies, Technology
- **Customer segments:** Consumer, Corporate, Home Office
- **Regions:** Central, East, South, West

### Key Takeaways

1. **Technology** is the most profitable category with a **17.4%** profit margin, followed closely by **Office Supplies** at **17.0%**.
2. **Furniture** significantly underperforms with only a **2.5%** profit margin and is the only category showing a regional loss (Central region).
3. **High-discount orders (≥ 50%)** are entirely unprofitable, resulting in a combined loss of **$97,065.48** across 922 line items. These orders reduce total profit by approximately one-third.
4. The **Consumer** segment drives the majority of volume and profit across all categories.
5. The **West** region is the strongest performer for Office Supplies, while the **Central** region struggles with Furniture profitability.

### Recommendations

1. **Review Furniture strategy:** Investigate the causes of low Furniture margins, particularly in the Central region, and consider pricing adjustments or cost reduction initiatives.
2. **Restrict deep discounts:** Implement stricter governance on discounts ≥ 50%, as they are 100% loss-making and materially damage overall profitability.
3. **Leverage Technology strength:** Continue investing in the Technology category, which delivers the highest profit margin and strong sales growth.
4. **Segment-focused marketing:** The Consumer segment offers the highest volume opportunity; targeted campaigns in this segment could drive further growth.

---

*Report generated from Superstore sales management system data.*
