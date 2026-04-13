# extract.py
# RESPONSIBILITY: Step 1 of ETL — Read raw CSV files from the data/ folder
# Think of this as the "source connector" — it knows WHERE data comes from
# In a real pipeline, this could read from APIs, databases, or cloud storage instead

import pandas as pd
import os

# Path to the folder containing all downloaded Kaggle CSV files
DATA_DIR = "data/"

def extract():
    """
    Reads all raw CSV files into pandas DataFrames.
    Returns them as-is with no changes — extraction should NEVER modify data.
    That's the transform layer's job.
    """
    print("📥 Extracting raw data from CSV files...")

    # Each file maps to one table in the Olist dataset
    # pd.read_csv() reads the file and returns a DataFrame (like an in-memory table)
    orders = pd.read_csv(os.path.join(DATA_DIR, "olist_orders_dataset.csv"))
    # Contains one row per order — order ID, customer ID, status, timestamps

    order_items = pd.read_csv(os.path.join(DATA_DIR, "olist_order_items_dataset.csv"))
    # Contains one row per item inside an order — product ID, price, freight value

    customers = pd.read_csv(os.path.join(DATA_DIR, "olist_customers_dataset.csv"))
    # Contains customer info — city, state, unique customer ID

    products = pd.read_csv(os.path.join(DATA_DIR, "olist_products_dataset.csv"))
    # Contains product metadata — category name, dimensions, weight

    payments = pd.read_csv(os.path.join(DATA_DIR, "olist_order_payments_dataset.csv"))
    # Contains payment info per order — payment type, installments, value

    print(f"  ✅ Orders: {len(orders)} rows")
    print(f"  ✅ Order Items: {len(order_items)} rows")
    print(f"  ✅ Customers: {len(customers)} rows")
    print(f"  ✅ Products: {len(products)} rows")
    print(f"  ✅ Payments: {len(payments)} rows")

    # Return all DataFrames so the transform layer can use them
    return orders, order_items, customers, products, payments