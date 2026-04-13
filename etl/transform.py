# transform.py
# RESPONSIBILITY: Step 2 of ETL — Clean, filter, and reshape raw data
# This is the most important and complex layer.
# Goal: turn messy raw tables into clean, analytics-ready tables
# Output follows a "star schema": one fact table + multiple dimension tables
import pandas as pd

def transform(orders, order_items, customers, products, payments):
     # CLEAN ORDERS
    # -------------------------

    # Convert text timestamps to actual datetime objects so we can do date math
    # e.g. "2018-01-01 12:00:00" → datetime(2018, 1, 1, 12, 0, 0)
    orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])

    # Filter to only DELIVERED orders — we don't want cancelled/pending orders
    # polluting our revenue calculations
    orders = orders[orders["order_status"] == "delivered"].copy()
    # .copy() prevents a pandas warning about modifying a slice of a DataFrame

    # Extract year and month as separate columns — useful for time-based analysis
    # e.g. "What month had the highest revenue?"
    orders["year"] = orders["order_purchase_timestamp"].dt.year
    orders["month"] = orders["order_purchase_timestamp"].dt.month
     # CALCULATE REVENUE PER ORDER
    # -------------------------

    # One order can have multiple payments (e.g. split across credit cards)
    # groupby("order_id") groups all payment rows for the same order together
    # .sum() then adds up all payment_value amounts for that order
    order_revenue = (
        payments.groupby("order_id")["payment_value"]
        .sum()
        .reset_index()  # turns the grouped result back into a flat DataFrame
        .rename(columns={"payment_value": "total_revenue"}) ) # clearer column name
     # COUNT ITEMS PER ORDER
    # -------------------------

    # order_item_id is a sequence number (1, 2, 3...) per item in an order
    # counting it gives us how many items were in each order
    item_counts = (
        order_items.groupby("order_id")["order_item_id"]
        .count()
        .reset_index()
        .rename(columns={"order_item_id": "item_count"})
    )
     # BUILD FACT TABLE
    # -------------------------

    # The fact table is the central table in a star schema
    # It contains measurable business events (orders) and numeric metrics
    # We join revenue and item count onto each order using merge() (like SQL JOIN)
    fact_orders = (
        orders[["order_id", "customer_id", "order_status",
                "order_purchase_timestamp", "year", "month"]]
        .merge(order_revenue, on="order_id", how="left")
        # LEFT JOIN: keep all orders, attach revenue where available
        .merge(item_counts, on="order_id", how="left")
        # LEFT JOIN: keep all orders, attach item count where available
    )
       # BUILD DIMENSION TABLES
    dim_customers = customers[
        ["customer_id", "customer_city", "customer_state"]
        ].drop_duplicates()

    # dim_products: describes each product
    dim_products = products[
        ["product_id", "product_category_name"]
    ].drop_duplicates()

    # Fill missing category names with "unknown" so we don't have NULLs
    # NULL values in dimension tables cause confusing gaps in reports
    dim_products["product_category_name"] = (
        dim_products["product_category_name"].fillna("unknown")
    )

    print(f"  ✅ fact_orders: {len(fact_orders)} rows")
    print(f"  ✅ dim_customers: {len(dim_customers)} rows")
    print(f"  ✅ dim_products: {len(dim_products)} rows")

    return fact_orders, dim_customers, dim_products