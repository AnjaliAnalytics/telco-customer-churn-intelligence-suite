import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("="*60)
print("STARTING ENTERPRISE EXPLORATORY DATA ANALYSIS (EDA)")
print("="*60)

# Setup output directory for charts
os.makedirs("dashboards", exist_ok=True)

# 1. INGESTION LAYER
db_path = "data/enterprise_data.db"
conn = sqlite3.connect(db_path)
df = pd.read_sql("SELECT * FROM clean_customer_master", conn)
conn.close()

print(f"Loaded Master Dataset -> Total Records: {len(df)}, Features: {len(df.columns)}")

# -------------------------------------------------------------
# 2. EDA & STATISTICAL ANALYSIS PIPELINE
# -------------------------------------------------------------

# A. Customer Distribution & Tenure Analysis
# Business Decision: Understand customer lifespan distributions to target retention programs effectively.
print("\n--- A. Customer Tenure & Distribution Analysis ---")
print(df['tenure'].describe())

plt.figure(figsize=(10, 6))
sns.histplot(df['tenure'], bins=30, kde=True, color='royalblue')
plt.title('Enterprise Customer Tenure Distribution')
plt.xlabel('Tenure (Months)')
plt.ylabel('Customer Count')
plt.savefig('dashboards/customer_tenure_distribution.png')
plt.close()
print("Saved: dashboards/customer_tenure_distribution.png")


# B. Revenue Trends & Monthly Charges Analysis
# Business Decision: Analyze pricing tiers and monthly revenue concentration to optimize pricing strategies.
print("\n--- B. Revenue & Monthly Charges Analysis ---")
print(df['monthly_charges'].describe())

plt.figure(figsize=(10, 6))
sns.boxplot(x=df['monthly_charges'], color='teal')
plt.title('Monthly Charges Boxplot (Outlier & Spread Analysis)')
plt.xlabel('Monthly Charges ($)')
plt.savefig('dashboards/monthly_charges_boxplot.png')
plt.close()
print("Saved: dashboards/monthly_charges_boxplot.png")


# C. Missing Data & Duplicate Analysis Validation
# Business Decision: Verify that data quality cleaning in Phase 6 successfully eliminated structural nulls and duplicates.
print("\n--- C. Missing Data & Duplicate Audit ---")
missing_counts = df.isnull().sum()
duplicate_count = df.duplicated(subset=['customer_id']).sum()
print(f"Missing Values per Column:\n{missing_counts[missing_counts > 0] if not missing_counts[missing_counts > 0].empty else 'Zero Missing Values Found'}")
print(f"Duplicate Customer IDs Found: {duplicate_count}")


# D. Correlation Analysis (Numeric Features)
# Business Decision: Identify multicollinearity and key drivers impacting customer spend and lifecycle.
print("\n--- D. Correlation Analysis ---")
numeric_cols = ['tenure', 'monthly_charges', 'total_charges', 'data_quality_score']
corr_matrix = df[numeric_cols].corr()
print(corr_matrix)

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title('Enterprise Feature Correlation Matrix')
plt.savefig('dashboards/correlation_matrix.png')
plt.close()
print("Saved: dashboards/correlation_matrix.png")


# E. Customer Segmentation & Churn Breakdown
# Business Decision: Correlate contract commitments directly with churn behavior to drive executive retention strategies.
print("\n--- E. Churn vs Contract Type Segmentation ---")
churn_contract = pd.crosstab(df['contract_type'], df['churn'], normalize='index') * 100
print(churn_contract)

plt.figure(figsize=(8, 6))
sns.countplot(data=df, x='contract_type', hue='churn', palette='Set2')
plt.title('Churn Count by Contract Commitment Tier')
plt.xlabel('Contract Type')
plt.ylabel('Customer Count')
plt.savefig('dashboards/churn_by_contract.png')
plt.close()
print("Saved: dashboards/churn_by_contract.png")

print("="*60)
print("SUCCESS: Exploratory Data Analysis completed and charts rendered!")
print("="*60)