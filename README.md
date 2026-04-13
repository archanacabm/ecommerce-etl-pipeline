# E-Commerce ETL Pipeline

A beginner data engineering project that builds an ETL pipeline
using the Olist Brazilian E-Commerce dataset.

## What it does
- Extracts raw CSV data from Kaggle
- Transforms it into a star schema (fact + dimension tables)
- Loads it into a local SQLite database

## Tech Stack
- Python, Pandas, SQLAlchemy, SQLite

## How to Run
1. Download dataset CSVs into `data/` from Kaggle
2. Install dependencies: `pip install -r requirements.txt`
3. Run pipeline: `python main.py`
4. Explore DB with DB Browser for SQLite

## Schema
- `fact_orders` — one row per delivered order with revenue & item count
- `dim_customers` — customer city and state
- `dim_products` — product category