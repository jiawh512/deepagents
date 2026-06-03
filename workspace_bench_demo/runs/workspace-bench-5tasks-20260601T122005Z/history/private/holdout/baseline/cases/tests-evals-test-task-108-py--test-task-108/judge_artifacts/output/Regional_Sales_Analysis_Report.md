# Regional Sales Analysis Report

## 1. Overview

This report combines and analyzes sales data from the Superstore sales management system. Data sources include:

- **Sales Data**: Four regional sales files (Central, East, South, West) from `/Sales Management/Regional Sales Data/`
- **Product Information**: Product catalog from `/Sales Management/Product Information/product_catalog.json`
- **Customer Information**: Customer list from `/Sales Management/Customer Files/customer_list.csv`

**Total Data Scope**: 9,994 transaction rows across 5,009 unique orders, spanning 3 product categories, 3 customer segments, and 4 regions.

| Dimension       | Values                                              |
|-----------------|-----------------------------------------------------|
| **Categories**  | Furniture, Office Supplies, Technology              |
| **Segments**    | Consumer, Corporate, Home Office                    |
| **Regions**     | Central, East, South, West                          |
| **Total Orders**| 5,009                                               |

---

## 2. Category × Region Cross-Summarization

The following table presents sales, profits, and number of orders aggregated by **Category × Region** (12 cross-groupings = 3 Categories × 4 Regions).

| Category         | Region   | Sales ($)    | Profit ($)   | Number of Orders |
|------------------|----------|--------------|--------------|------------------|
| Furniture        | Central  | 163,797.16   | -2,871.05    | 403              |
| Furniture        | East     | 208,291.20   | 3,046.17     | 488              |
| Furniture        | South    | 117,298.68   | 6,771.21     | 278              |
| Furniture        | West     | 252,612.74   | 11,504.95    | 595              |
| Office Supplies  | Central  | 167,026.42   | 8,879.98     | 880              |
| Office Supplies  | East     | 205,516.06   | 41,014.58    | 1,074            |
| Office Supplies  | South    | 125,651.31   | 19,986.39    | 619              |
| Office Supplies  | West     | 220,853.25   | 52,609.85    | 1,169            |
| Technology       | Central  | 170,416.31   | 33,697.43    | 356              |
| Technology       | East     | 264,973.98   | 47,462.04    | 443              |
| Technology       | South    | 148,771.91   | 19,991.83    | 255              |
| Technology       | West     | 251,991.83   | 44,303.65    | 490              |

---

## 3. Category × Segment Cross-Summarization

The following table presents sales, profits, and number of orders aggregated by **Category × Segment** (9 cross-groupings = 3 Categories × 3 Segments).

| Category         | Segment      | Sales ($)    | Profit ($)   | Number of Orders |
|------------------|--------------|--------------|--------------|------------------|
| Furniture        | Consumer     | 391,049.31   | 6,991.08     | 917              |
| Furniture        | Corporate    | 229,019.79   | 7,584.82     | 540              |
| Furniture        | Home Office  | 121,930.70   | 3,875.38     | 307              |
| Office Supplies  | Consumer     | 363,952.14   | 56,330.32    | 1,922            |
| Office Supplies  | Corporate    | 230,676.46   | 40,227.32    | 1,142            |
| Office Supplies  | Home Office  | 124,418.43   | 25,933.16    | 678              |
| Technology       | Consumer     | 406,399.90   | 70,797.81    | 809              |
| Technology       | Corporate    | 246,450.12   | 44,167.00    | 454              |
| Technology       | Home Office  | 183,304.02   | 30,490.14    | 281              |

---

## 4. Category Profit Margin Analysis

**Formula**: Profit Margin = Profit ÷ Sales × 100%

| Category         | Total Sales ($) | Total Profit ($) | Number of Orders | Profit Margin |
|------------------|-----------------|------------------|------------------|---------------|
| **Technology**   | 836,154.03      | 145,454.95       | 1,544            | **17.40%**    |
| Office Supplies  | 719,047.03      | 122,490.80       | 3,742            | 17.04%        |
| Furniture        | 741,999.80      | 18,451.27        | 1,764            | 2.49%         |

### Key Findings:

- **Highest Profit Margin**: **Technology** at approximately **17.4%**, generating $145,454.95 in profit from $836,154.03 in sales across 1,544 orders.
- **Lowest Profit Margin**: **Furniture** at approximately **2.5%**, generating only $18,451.27 in profit from $741,999.80 in sales across 1,764 orders. Notably, the Furniture category in the Central region posted negative profit (-$2,871.05), dragging down overall Furniture margins.
- **Office Supplies**: Middle ground at approximately **17.0%** profit margin, with $122,490.80 profit from $719,047.03 in sales.

---

## 5. High Discount Order Analysis (Discount ≥ 50%)

### Summary

Orders with a discount of **50% or greater** were isolated and analyzed for profitability.

| Metric                                  | Value             |
|-----------------------------------------|-------------------|
| Number of transaction rows              | **922**           |
| Number of unique orders                 | **729**           |
| Total Sales (high discount orders)      | $123,147.28       |
| Total Profit (high discount orders)     | **-$97,065.48**   |
| Number of losing orders                 | **729 (100%)**    |
| Number of profitable orders             | **0 (0%)**        |

### By Category (High Discount Orders)

| Category         | Sales ($)   | Profit ($)     | Orders (Unique) | Profit Margin   |
|------------------|-------------|----------------|-----------------|-----------------|
| Furniture        | 30,087.55   | -22,710.79     | 188             | -75.48%         |
| Office Supplies  | 39,523.15   | -47,140.14     | 573             | -119.27%        |
| Technology       | 53,536.58   | -27,214.55     | 33              | -50.83%         |

### Conclusion: Impact of High Discounts

1. **All 922 transaction rows (729 unique orders) with discount ≥ 50% resulted in a loss** — the loss rate is **100%**.
2. The total loss from high-discount orders was **-$97,065.48**, which represents a significant drag on overall profitability.
3. **Overall comparison**: The entire business generated $286,397.02 in profit on $2,297,200.86 in sales (12.47% overall margin). The high-discount segment alone destroyed approximately **33.9%** of total company profits.
4. **Office Supplies** suffered the worst on a margin basis under heavy discounting (-119.27%), primarily due to the high volume of deeply discounted orders (573 unique orders).
5. **Recommendation**: Orders with discounts of 50% or higher are unequivocally unprofitable across all categories. The company should consider capping discounts at a level that preserves positive margins, particularly for Office Supplies and Furniture.

---

## 6. Overall Summary

| Metric                          | Value               |
|---------------------------------|---------------------|
| Total Orders                    | 5,009               |
| Total Transaction Rows          | 9,994               |
| Total Sales                     | $2,297,200.86       |
| Total Profit                    | $286,397.02         |
| Overall Profit Margin           | 12.47%              |
| Product Categories              | 3                   |
| Customer Segments               | 3                   |
| Regions                         | 4                   |

The Technology category delivers the best returns with a 17.4% profit margin, while Furniture struggles at just 2.5%. High-discount orders (≥50%) are universally unprofitable and represent a critical area for policy improvement.
