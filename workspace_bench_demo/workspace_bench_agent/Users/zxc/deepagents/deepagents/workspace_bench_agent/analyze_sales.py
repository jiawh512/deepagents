#!/usr/bin/env python3
"""
Comprehensive Sales Data Analysis Script
Combines regional sales data, product catalog, and customer info
to produce cross-summaries by Category×Region and Category×Segment.
"""

import csv
import json
import os
from collections import defaultdict

BASE_DIR = "/Users/zxc/deepagents/deepagents/workspace_bench_agent/Sales_Management"

# ─── Load product catalog ───
def load_products():
    with open(os.path.join(BASE_DIR, "Product_Information", "product_catalog.json")) as f:
        data = json.load(f)
    prod_map = {}
    for p in data["products"]:
        pid = p["Product ID"]
        prod_map[pid] = {
            "Category": p.get("Category") or "Unknown",
            "Sub-Category": p.get("Sub-Category") or "Unknown",
            "Product Name": p.get("Product Name") or "Unknown",
        }
    return prod_map

# ─── Load customer info ───
def load_customers():
    cust_map = {}
    with open(os.path.join(BASE_DIR, "Customer_Profiles", "customer_list.csv")) as f:
        reader = csv.DictReader(f)
        for row in reader:
            cid = row["Customer ID"]
            seg = row.get("Segment", "").strip()
            if not seg:
                seg = "Unknown"
            cust_map[cid] = {
                "Customer Name": row.get("Customer Name", ""),
                "Segment": seg,
                "City": row.get("City", ""),
                "State": row.get("State", ""),
            }
    return cust_map

# ─── Load regional sales data ───
def load_regional_sales():
    regions = ["East", "Central", "South", "West"]
    all_orders = []
    for region in regions:
        fpath = os.path.join(BASE_DIR, "Regional_Sales_Data", f"{region}_sales_2017.csv")
        with open(fpath) as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["SourceRegion"] = region
                all_orders.append(row)
    return all_orders

# ─── Load high discount orders ───
def load_high_discount_orders():
    fpath = os.path.join(BASE_DIR, "Regional_Sales_Data", "high_discount_orders.csv")
    orders = []
    with open(fpath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            orders.append(row)
    return orders

def safe_float(v, default=0.0):
    try:
        return float(v)
    except (ValueError, TypeError):
        return default

# ─── Main analysis ───
def main():
    products = load_products()
    customers = load_customers()
    orders = load_regional_sales()
    high_discount = load_high_discount_orders()

    print(f"Loaded {len(products)} products, {len(customers)} customers, {len(orders)} orders, {len(high_discount)} high-discount orders")

    # ── Enrich orders with Category & Segment ──
    enriched = []
    for o in orders:
        pid = o["Product ID"]
        cid = o["Customer ID"]
        cat = products.get(pid, {}).get("Category", "Unknown")
        seg = customers.get(cid, {}).get("Segment", "Unknown")
        region = o.get("Region", o.get("SourceRegion", "Unknown"))
        sales = safe_float(o.get("Sales"))
        profit = safe_float(o.get("Profit"))
        qty = safe_float(o.get("Quantity"))
        discount = safe_float(o.get("Discount"))
        enriched.append({
            "Order ID": o["Order ID"],
            "Category": cat,
            "Segment": seg,
            "Region": region,
            "Sales": sales,
            "Profit": profit,
            "Quantity": qty,
            "Discount": discount,
        })

    # ── Category × Region Summary ──
    cat_region = defaultdict(lambda: {"sales": 0.0, "profit": 0.0, "orders": set()})
    for e in enriched:
        key = (e["Category"], e["Region"])
        cat_region[key]["sales"] += e["Sales"]
        cat_region[key]["profit"] += e["Profit"]
        cat_region[key]["orders"].add(e["Order ID"])

    print("\n=== Category × Region Summary ===")
    print(f"{'Category':<20} {'Region':<12} {'Sales':>15} {'Profit':>15} {'Order Count':>12} {'Profit Margin':>15}")
    print("=" * 90)
    cat_region_rows = []
    for (cat, reg), vals in sorted(cat_region.items()):
        margin = (vals["profit"] / vals["sales"] * 100) if vals["sales"] != 0 else 0
        cat_region_rows.append((cat, reg, vals["sales"], vals["profit"], len(vals["orders"]), margin))
        print(f"{cat:<20} {reg:<12} {vals['sales']:>15.2f} {vals['profit']:>15.2f} {len(vals['orders']):>12} {margin:>14.2f}%")

    # ── Category × Segment Summary ──
    cat_seg = defaultdict(lambda: {"sales": 0.0, "profit": 0.0, "orders": set()})
    for e in enriched:
        key = (e["Category"], e["Segment"])
        cat_seg[key]["sales"] += e["Sales"]
        cat_seg[key]["profit"] += e["Profit"]
        cat_seg[key]["orders"].add(e["Order ID"])

    print("\n=== Category × Segment Summary ===")
    print(f"{'Category':<20} {'Segment':<15} {'Sales':>15} {'Profit':>15} {'Order Count':>12} {'Profit Margin':>15}")
    print("=" * 92)
    cat_seg_rows = []
    for (cat, seg), vals in sorted(cat_seg.items()):
        margin = (vals["profit"] / vals["sales"] * 100) if vals["sales"] != 0 else 0
        cat_seg_rows.append((cat, seg, vals["sales"], vals["profit"], len(vals["orders"]), margin))
        print(f"{cat:<20} {seg:<15} {vals['sales']:>15.2f} {vals['profit']:>15.2f} {len(vals['orders']):>12} {margin:>14.2f}%")

    # ── Category-level profit margins ──
    cat_totals = defaultdict(lambda: {"sales": 0.0, "profit": 0.0})
    for e in enriched:
        cat_totals[e["Category"]]["sales"] += e["Sales"]
        cat_totals[e["Category"]]["profit"] += e["Profit"]

    print("\n=== Category Profit Margins ===")
    cat_margins = []
    for cat, vals in sorted(cat_totals.items()):
        margin = (vals["profit"] / vals["sales"] * 100) if vals["sales"] != 0 else 0
        cat_margins.append((cat, margin, vals["sales"], vals["profit"]))
        print(f"{cat:<20} Sales: {vals['sales']:>12.2f}  Profit: {vals['profit']:>12.2f}  Margin: {margin:>7.2f}%")

    cat_margins.sort(key=lambda x: x[1])
    lowest = cat_margins[0]
    highest = cat_margins[-1]
    print(f"\n>>> Highest profit margin: {highest[0]} ({highest[1]:.2f}%)")
    print(f">>> Lowest profit margin:  {lowest[0]} ({lowest[1]:.2f}%)")

    # ── High Discount Orders Analysis (discount >= 50%) ──
    print("\n=== High Discount Orders Analysis (Discount >= 50%) ===")
    
    # From enriched data (all orders with discount >= 0.5)
    high_disc_orders_enriched = [e for e in enriched if e["Discount"] >= 0.5]
    total_hd_sales = sum(e["Sales"] for e in high_disc_orders_enriched)
    total_hd_profit = sum(e["Profit"] for e in high_disc_orders_enriched)
    hd_order_count = len(set(e["Order ID"] for e in high_disc_orders_enriched))
    hd_line_count = len(high_disc_orders_enriched)
    
    print(f"Total orders with discount >= 50%: {hd_order_count}")
    print(f"Total line items: {hd_line_count}")
    print(f"Total Sales: ${total_hd_sales:.2f}")
    print(f"Total Profit: ${total_hd_profit:.2f}")
    
    loss_count = sum(1 for e in high_disc_orders_enriched if e["Profit"] < 0)
    gain_count = sum(1 for e in high_disc_orders_enriched if e["Profit"] >= 0)
    print(f"Orders at a loss (profit < 0): {loss_count}")
    print(f"Orders at a gain (profit >= 0): {gain_count}")
    
    if total_hd_profit < 0:
        print(f">>> CONCLUSION: Orders with discount >= 50% result in a NET LOSS of ${abs(total_hd_profit):.2f}")
    else:
        print(f">>> CONCLUSION: Orders with discount >= 50% result in a NET GAIN of ${total_hd_profit:.2f}")

    # Also check from the high_discount_orders.csv file
    print("\n--- Verification from high_discount_orders.csv ---")
    hd_sales = sum(safe_float(o.get("Sales")) for o in high_discount)
    hd_profit = sum(safe_float(o.get("Profit")) for o in high_discount)
    hd_count = len(high_discount)
    print(f"File has {hd_count} line items")
    print(f"Sales: ${hd_sales:.2f}, Profit: ${hd_profit:.2f}")

    # ── Detailed high discount by category ──
    hd_by_cat = defaultdict(lambda: {"sales": 0.0, "profit": 0.0, "count": 0})
    for e in high_disc_orders_enriched:
        hd_by_cat[e["Category"]]["sales"] += e["Sales"]
        hd_by_cat[e["Category"]]["profit"] += e["Profit"]
        hd_by_cat[e["Category"]]["count"] += 1

    print("\nHigh Discount Orders by Category:")
    for cat, vals in sorted(hd_by_cat.items()):
        print(f"  {cat:<20} Items: {vals['count']:>5}  Sales: ${vals['sales']:>10.2f}  Profit: ${vals['profit']:>10.2f}")

    # ── Return all data for report generation ──
    return {
        "cat_region": cat_region_rows,
        "cat_seg": cat_seg_rows,
        "cat_margins": cat_margins,
        "highest_margin": highest,
        "lowest_margin": lowest,
        "high_discount": {
            "order_count": hd_order_count,
            "line_count": hd_line_count,
            "total_sales": total_hd_sales,
            "total_profit": total_hd_profit,
            "loss_count": loss_count,
            "gain_count": gain_count,
            "is_loss": total_hd_profit < 0,
            "by_category": {k: dict(v) for k, v in hd_by_cat.items()},
        }
    }

if __name__ == "__main__":
    result = main()
    # Save results as JSON for report generation
    with open("/Users/zxc/deepagents/deepagents/workspace_bench_agent/analysis_results.json", "w") as f:
        json.dump(result, f, indent=2, default=str)
    print("\n\nAnalysis results saved to analysis_results.json")
