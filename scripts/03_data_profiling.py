import sqlite3
import pandas as pd
import numpy as np

# Define database path
db_path = "data/enterprise_data.db"

print("="*60)
print("STARTING ENTERPRISE DATA PROFILING & QUALITY ASSESSMENT")
print("="*60)

# Connect to SQLite database
conn = sqlite3.connect(db_path)

# Load raw tables into DataFrames
df_demographics = pd.read_sql("SELECT * FROM raw_customers_demographics", conn)
df_services = pd.read_sql("SELECT * FROM raw_customer_services", conn)
df_billing = pd.read_sql("SELECT * FROM raw_billing_transactions", conn)

conn.close()

# -------------------------------------------------------------
profiling_results = {}
# -------------------------------------------------------------

def profile_dataset(df, name):
    print(f"\n--- PROFILING TABLE: {name} ---")
    
    # 1. Row & Column Count
    rows, cols = df.shape
    print(f"Total Rows: {rows} | Total Columns: {cols}")
    
    # 2. Duplicate Records Check
    duplicates = df.duplicated().sum()
    print(f"Duplicate Rows Count: {duplicates}")
    
    # 3. Missing / Null Values & Data Types
    print("\n[Data Types, Nulls & Completeness]:")
    summary = pd.DataFrame({
        'Data_Type': df.dtypes,
        'Null_Count': df.isnull().sum(),
        'Completeness_%': ((rows - df.isnull().sum()) / rows) * 100
    })
    print(summary)
    
    # 4. Unique Values Breakdown
    print("\n[Unique Value Counts]:")
    print(df.nunique())

# Execute profiling per table
profile_dataset(df_demographics, "raw_customers_demographics")
profile_dataset(df_services, "raw_customer_services")
profile_dataset(df_billing, "raw_billing_transactions")

# -------------------------------------------------------------
# SPECIFIC ANOMALY & BUSINESS RULE VALIDATION
# -------------------------------------------------------------
print("\n" + "="*60)
print("DEEP-DIVE BUSINESS RULE & OUTLIER AUDIT")
print("="*60)

# A. Demographic Outliers: Negative Tenures
invalid_tenure = df_demographics[df_demographics['tenure'] < 0]
print(f"1. Business Rule Violation - Negative Tenures Found: {len(invalid_tenure)} rows")

# B. Billing Integrity: Blank Space Strings in Total Charges
# In raw CSV dumps, missing numeric fields often hide as whitespace ' ' strings
blank_total_charges = df_billing[df_billing['total_charges'].astype(str).str.strip() == '']
print(f"2. Data Quality Issue - Blank String Padding in 'total_charges': {len(blank_total_charges)} rows")

# C. Financial Outliers: Zero or Negative Monthly Charges
invalid_monthly = df_billing[df_billing['monthly_charges'] <= 0]
print(f"3. Financial Outlier Check - Non-Positive Monthly Charges: {len(invalid_monthly)} rows")

print("\n" + "="*60)
print("PROFILING COMPLETE. Review findings above for data cleaning strategy.")
print("="*60)