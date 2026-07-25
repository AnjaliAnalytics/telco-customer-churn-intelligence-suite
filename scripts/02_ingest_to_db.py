import os
import sqlite3
import pandas as pd

# Define paths
db_path = "data/enterprise_data.db"
os.makedirs("data", exist_ok=True)

# Connect to SQLite database (creates it if it doesn't exist)
conn = sqlite3.connect(db_path)

# Load raw CSV files into pandas DataFrames
df_demographics = pd.read_csv("data/raw/customers_demographics_raw.csv")
df_services = pd.read_csv("data/raw/customer_services_raw.csv")
df_billing = pd.read_csv("data/raw/billing_transactions_raw.csv")

# Write DataFrames into SQLite database tables (raw layer)
df_demographics.to_sql("raw_customers_demographics", conn, if_exists="replace", index=False)
df_services.to_sql("raw_customer_services", conn, if_exists="replace", index=False)
df_billing.to_sql("raw_billing_transactions", conn, if_exists="replace", index=False)

conn.close()

print("SUCCESS: Raw tables successfully ingested into SQLite database at data/enterprise_data.db!")