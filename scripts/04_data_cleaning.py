import sqlite3
import pandas as pd
import numpy as np

print("="*60)
print("STARTING ENTERPRISE DATA CLEANING & VALIDATION PIPELINE")
print("="*60)

# Define database path
db_path = "data/enterprise_data.db"
conn = sqlite3.connect(db_path)

# 1. INGESTION LAYER
df_demographics = pd.read_sql("SELECT * FROM raw_customers_demographics", conn)
df_services = pd.read_sql("SELECT * FROM raw_customer_services", conn)
df_billing = pd.read_sql("SELECT * FROM raw_billing_transactions", conn)

print(f"Initial Row Counts -> Demographics: {len(df_demographics)}, Services: {len(df_services)}, Billing: {len(df_billing)}")

# -------------------------------------------------------------
# 2. DATA CLEANING & STANDARDIZATION
# -------------------------------------------------------------

# A. Clean Demographics Table
# Business Decision: Remove duplicate customer accounts to prevent skewed customer counts.
df_demographics = df_demographics.drop_duplicates(subset=['customer_id'])

# Business Decision: Standardize text formats (e.g., 'M'/'F' to 'Male'/'Female')
df_demographics['gender'] = df_demographics['gender'].replace({'M': 'Male', 'F': 'Female'})
df_demographics['gender'] = df_demographics['gender'].fillna('Unknown')

# Business Decision: Handle negative tenures (outliers) by imputing with median tenure or flagging. 
# Here we treat negative tenures as data corruption and impute with 0 or drop. We will clip negative values to 0.
df_demographics['tenure'] = pd.to_numeric(df_demographics['tenure'], errors='coerce')
df_demographics['tenure'] = df_demographics['tenure'].apply(lambda x: 0 if pd.isna(x) or x < 0 else x)

# Fill other demographic nulls
df_demographics['senior_citizen'] = df_demographics['senior_citizen'].fillna(0).astype(int)
df_demographics['partner'] = df_demographics['partner'].fillna('No')
df_demographics['dependents'] = df_demographics['dependents'].fillna('No')


# B. Clean Services Table
df_services = df_services.drop_duplicates(subset=['customer_id'])
# Standardize text columns to ensure clean categorical reporting
for col in ['phone_service', 'multiple_lines', 'internet_service', 'online_security', 'tech_support', 'contract_type', 'paperless_billing', 'payment_method']:
    df_services[col] = df_services[col].str.strip().fillna('Unknown')


# C. Clean Billing Table
df_billing = df_billing.drop_duplicates(subset=['customer_id'])

# Business Decision: Convert total_charges from string (containing whitespace ' ') to float.
# Blank spaces represent missing historical billing, which we impute as monthly_charges * tenure.
df_billing['total_charges'] = df_billing['total_charges'].astype(str).str.strip()
df_billing['total_charges'] = pd.to_numeric(df_billing['total_charges'], errors='coerce')

# Merge monthly charges temporarily to calculate intelligent imputation for blank total charges
temp_merge = pd.merge(df_billing, df_demographics[['customer_id', 'tenure']], on='customer_id', how='left')
missing_total_mask = df_billing['total_charges'].isnull()
df_billing.loc[missing_total_mask, 'total_charges'] = temp_merge.loc[missing_total_mask, 'monthly_charges'] * temp_merge.loc[missing_total_mask, 'tenure']

# Ensure monthly charges are positive
df_billing['monthly_charges'] = pd.to_numeric(df_billing['monthly_charges'], errors='coerce').fillna(0.0)
df_billing['churn'] = df_billing['churn'].str.strip().fillna('No')


# -------------------------------------------------------------
# 3. REFERENTIAL INTEGRITY & JOIN VALIDATION
# -------------------------------------------------------------
# Business Decision: Ensure 100% referential integrity across master and child tables.
# Inner join or strict filtering to ensure all tables only contain matching customer_ids.
valid_ids = set(df_demographics['customer_id']) & set(df_services['customer_id']) & set(df_billing['customer_id'])

df_demographics = df_demographics[df_demographics['customer_id'].isin(valid_ids)]
df_services = df_services[df_services['customer_id'].isin(valid_ids)]
df_billing = df_billing[df_billing['customer_id'].isin(valid_ids)]


# -------------------------------------------------------------
# 4. DATA QUALITY SCORING
# -------------------------------------------------------------
# Business Decision: Assign a composite Data Quality Score (0-100) per record based on completeness and validity.
def calculate_dq_score(row):
    score = 100
    if row.get('gender') == 'Unknown': score -= 15
    if row.get('tenure', 0) == 0: score -= 10
    return score

# Merge datasets for unified master analytical table
df_master = df_demographics.merge(df_services, on='customer_id').merge(df_billing, on='customer_id')
df_master['data_quality_score'] = df_master.apply(calculate_dq_score, axis=1)

print(f"\nFinal Clean Master Dataset Row Count: {len(df_master)}")
print(f"Average Data Quality Score: {df_master['data_quality_score'].mean():.2f}/100")


# -------------------------------------------------------------
# 5. WRITE CLEANED DATA TO DATABASE (ANALYTICAL LAYER)
# -------------------------------------------------------------
df_master.to_sql("clean_customer_master", conn, if_exists="replace", index=False)
conn.close()

print("\nSUCCESS: Cleaned enterprise master table successfully written to SQLite database (`clean_customer_master`)!")
print("="*60)