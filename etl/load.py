# load.py
# RESPONSIBILITY: Step 3 of ETL — Write transformed data into SQLite database
# This is the final step — persisting clean data so it can be queried later
# SQLAlchemy is used as the database connector (it supports many DBs, not just SQLite)

from sqlalchemy import create_engine

# Path where the SQLite database file will be created
# SQLite stores everything in a single .db file — no server needed
DB_PATH = "db/ecommerce.db"

def load(fact_orders, dim_customers, dim_products):
    """
    Writes all transformed DataFrames into SQLite as separate tables.

    if_exists="replace" means:
      - If the table already exists, DROP it and recreate it
      - This makes the pipeline idempotent (safe to run multiple times)
      - In production you might use "append" or upsert logic instead
    """
    print("💾 Loading data into SQLite database...")

    # Create a connection to the SQLite database
    # The file is created automatically if it doesn't exist
    engine = create_engine(f"sqlite:///{DB_PATH}")

    # Write each DataFrame to its own table in the database
    # index=False prevents pandas from writing the row number as an extra column
    fact_orders.to_sql("fact_orders", engine, if_exists="replace", index=False)
    print("  ✅ fact_orders table written")

    dim_customers.to_sql("dim_customers", engine, if_exists="replace", index=False)
    print("  ✅ dim_customers table written")

    dim_products.to_sql("dim_products", engine, if_exists="replace", index=False)
    print("  ✅ dim_products table written")

    print(f"\n  📁 Database saved at: {DB_PATH}")