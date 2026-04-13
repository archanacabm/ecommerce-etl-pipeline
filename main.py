# main.py
# RESPONSIBILITY: The pipeline entry point — runs all 3 ETL steps in order
# This is the only file you need to run: `python main.py`
# In production, an orchestrator like Airflow would call this automatically

import os
from etl.extract import extract
from etl.transform import transform
from etl.load import load

# Create the db/ folder if it doesn't exist yet
# exist_ok=True means no error if it already exists
os.makedirs("db", exist_ok=True)

def run_pipeline():
    """
    Orchestrates the full ETL pipeline:
      1. Extract  → read raw CSV files
      2. Transform → clean and reshape data
      3. Load     → write to SQLite database
    """
    print("=" * 40)
    print("🚀 Starting E-Commerce ETL Pipeline")
    print("=" * 40)

    # Step 1: Extract — get raw data from source
    orders, order_items, customers, products, payments = extract()

    # Step 2: Transform — clean and model the data
    fact_orders, dim_customers, dim_products = transform(
        orders, order_items, customers, products, payments
    )

    # Step 3: Load — persist to database
    load(fact_orders, dim_customers, dim_products)

    print("\n" + "=" * 40)
    print("✅ Pipeline Complete!")
    print("=" * 40)

# This block ensures run_pipeline() only runs when you execute this file directly
# It won't run if another file imports from main.py
if __name__ == "__main__":
    run_pipeline()