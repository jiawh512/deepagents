# Regional Sales Analysis Report

## Overview
- **Order analysis total:** 9994 order line items
- **Product categories:** 3 (Furniture, Office Supplies, Technology)
- **Customer segments:** Consumer, Corporate, Home Office
- **Regions:** Central, East, South, West

---

## 1. Category × Region Cross-Summary

*Unified calculation formula: Profit Margin = Profit ÷ Sales × 100%*

| Category | Region | Sales | Profit | Number of Orders |
|----------|--------|-------|--------|-----------------|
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

---

## 2. Category × Segment Cross-Summary

| Category | Segment | Sales | Profit | Number of Orders |
|----------|---------|-------|--------|-----------------|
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

*Profit margin = profit ÷ sales × 100%*

| Category | Total Sales | Total Profit | Profit Margin |
|----------|-------------|--------------|---------------|
| Technology | 836,154.03 | 145,454.95 | 17.40% |
| Office Supplies | 719,047.03 | 122,490.80 | 17.04% |
| Furniture | 741,999.80 | 18,451.27 | 2.49% |

**Highest profit margin:** **Technology** — 17.40%
**Lowest profit margin:** **Furniture** — 2.49%

### Key Findings:
- **Technology** has the highest profit margin at **17.40%**, significantly outperforming other categories.
- **Furniture** has the lowest profit margin at **2.49%**, indicating very thin profitability.
- **Office Supplies** falls in the middle with a margin of **17.04%**.

---

## 4. Analysis of Orders with Discount ≥ 50%

- **Total high-discount orders (rows with discount ≥ 50%):** 922
- **Total sales from high-discount orders:** $123,147.28
- **Total profit from high-discount orders:** $-97,065.48
- **Number of losing orders (profit < 0):** 922
- **Number of profitable orders (profit ≥ 0):** 0
- **Loss rate:** 100.0%

### Conclusion:
**All orders with a discount of ≥50% are operating at a loss.** The total loss amounts to $-97,065.48, with a 100% loss rate (all 922 orders are losing money). This indicates that deep discounting (≥50% off) is fundamentally unprofitable and is a major driver of negative profit impact across all product categories.

### Profit Impact Comparison:
- **Overall total profit:** $286,397.02
- **Profit from orders with discount < 50%:** $383,462.50
- **Profit from orders with discount ≥ 50%:** $-97,065.48
- Orders with discount ≥ 50% represent a significant drag on overall profitability. Without these deeply discounted orders, the company's overall profitability would be substantially higher.
