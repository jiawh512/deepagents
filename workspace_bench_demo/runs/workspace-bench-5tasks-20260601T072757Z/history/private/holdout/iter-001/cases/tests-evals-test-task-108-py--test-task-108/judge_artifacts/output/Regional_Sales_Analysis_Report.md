# Regional Sales Analysis Report

## 1. Overview

This report integrates sales data from four regions (Central, East, South, West), combined with the product catalog (3 categories: Furniture, Office Supplies, Technology) and customer information (3 segments: Consumer, Corporate, Home Office).

- **Total orders (line items) analyzed:** 9,994
- **Total unique order IDs:** 5,009
- **Total sales:** $2,297,200.86
- **Total profit:** $286,397.02

### Data Sources

| Source | File | Records |
|--------|------|---------|
| Regional Sales Data | Central_sales_2017.csv, East_sales_2017.csv, South_sales_2017.csv, West_sales_2017.csv | 9,994 rows |
| Product Catalog | product_catalog.json | 1,863 products |
| Customer Files | customer_list.csv | 794 customers |

### Customer Segments
- **Consumer**
- **Corporate**
- **Home Office**

### Regions
- **Central**
- **East**
- **South**
- **West**

---

## 2. Cross-Summary: Category × Region

| Category | Region | Sales ($) | Profit ($) | Number of Orders |
|:---------|:-------|----------:|----------:|-----------------:|
| Furniture | Central | 163,797.16 | -2,871.05 | 481 |
| Furniture | East | 208,291.20 | 3,046.17 | 601 |
| Furniture | South | 117,298.68 | 6,771.21 | 332 |
| Furniture | West | 252,612.74 | 11,504.95 | 707 |
| **Furniture Total** | | **741,999.78** | **18,451.28** | **2,121** |
| Office Supplies | Central | 167,026.42 | 8,879.98 | 1,422 |
| Office Supplies | East | 205,516.05 | 41,014.58 | 1,712 |
| Office Supplies | South | 125,651.31 | 19,986.39 | 995 |
| Office Supplies | West | 220,853.25 | 52,609.85 | 1,897 |
| **Office Supplies Total** | | **719,047.03** | **122,490.80** | **6,026** |
| Technology | Central | 170,416.31 | 33,697.43 | 420 |
| Technology | East | 264,973.98 | 47,462.04 | 535 |
| Technology | South | 148,771.91 | 19,991.83 | 293 |
| Technology | West | 251,991.83 | 44,303.65 | 599 |
| **Technology Total** | | **836,154.03** | **145,454.95** | **1,847** |

---

## 3. Cross-Summary: Category × Segment

| Category | Segment | Sales ($) | Profit ($) | Number of Orders |
|:---------|:--------|----------:|----------:|-----------------:|
| Furniture | Consumer | 391,049.31 | 6,991.08 | 1,113 |
| Furniture | Corporate | 229,019.79 | 7,584.82 | 646 |
| Furniture | Home Office | 121,930.70 | 3,875.38 | 362 |
| **Furniture Total** | | **741,999.80** | **18,451.28** | **2,121** |
| Office Supplies | Consumer | 363,952.14 | 56,330.32 | 3,127 |
| Office Supplies | Corporate | 230,676.46 | 40,227.32 | 1,820 |
| Office Supplies | Home Office | 124,418.43 | 25,933.16 | 1,079 |
| **Office Supplies Total** | | **719,047.03** | **122,490.80** | **6,026** |
| Technology | Consumer | 406,399.90 | 70,797.81 | 951 |
| Technology | Corporate | 246,450.12 | 44,167.00 | 554 |
| Technology | Home Office | 183,304.02 | 30,490.14 | 342 |
| **Technology Total** | | **836,154.04** | **145,454.95** | **1,847** |

---

## 4. Category Profit Margin Analysis

**Profit Margin = (Profit ÷ Sales) × 100%**

| Category | Sales ($) | Profit ($) | Profit Margin |
|:---------|----------:|----------:|-------------:|
| Furniture | 741,999.80 | 18,451.27 | **2.49%** |
| Office Supplies | 719,047.03 | 122,490.80 | **17.04%** |
| Technology | 836,154.03 | 145,454.95 | **17.40%** |

### Key Findings

- **Highest profit margin: Technology** — 17.40%
- **Lowest profit margin: Furniture** — 2.49%
- **Office Supplies** margin stands at 17.04%, very close to Technology.

Furniture is significantly less profitable than the other two categories, with a profit margin nearly 7x lower than Technology and Office Supplies. Within Furniture, the Central region even shows a loss (profit of -$2,871.05).

---

## 5. High Discount Order Analysis (Discount ≥ 50%)

### Summary

| Metric | Value |
|:-------|------:|
| Number of orders (line items) with discount ≥ 50% | **922** |
| Number of losing orders (profit < 0) | **922** |
| Loss percentage | **100.0%** |
| Total sales of high-discount orders | $123,147.28 |
| Total profit of high-discount orders | **-$97,065.48** |

### Conclusion

**Every single order with a discount of 50% or more resulted in a loss.** There are 922 such line items in the dataset, and all 922 have negative profit. The total loss from these high-discount orders is **-$97,065.48**, which represents a significant drain on overall profitability.

### Comparison with Overall Profit

| Scope | Sales ($) | Profit ($) | Profit Margin |
|:------|----------:|----------:|-------------:|
| All Orders | 2,297,200.86 | 286,397.02 | 12.47% |
| Orders with Discount ≥ 50% | 123,147.28 | -97,065.48 | -78.82% |
| Orders with Discount < 50% | 2,174,053.58 | 383,462.50 | 17.64% |

Excluding the high-discount orders, the remaining orders show a healthy profit margin of **17.64%**. This clearly demonstrates that excessive discounting (≥50%) is highly detrimental to profitability and should be strictly controlled or eliminated.

---

## 6. Conclusions and Recommendations

1. **Technology** is the most profitable category (17.40% margin) and should be prioritized in sales strategies.
2. **Furniture** has the lowest profit margin (2.49%) and the Central region shows a loss — cost structure and pricing for Furniture need review.
3. **Office Supplies** shows strong profitability (17.04%), comparable to Technology.
4. **High discounts (≥50%) are universally unprofitable** — every single order with a discount of 50% or more resulted in a loss, with a total loss of **-$97,065.48**.
5. **Recommendation:** Implement strict discount control policies, capping maximum discounts well below 50% to prevent guaranteed losses.
