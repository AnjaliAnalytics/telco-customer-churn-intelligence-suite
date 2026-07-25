import os
import pandas as pd
import numpy as np

# Ensure data/raw directory exists
os.makedirs("data/raw", exist_ok=True)

np.random.seed(42)
n_rows = 5000

# 1. Generate Raw Customer Demographics
customer_ids = [f"CUST-{str(i).zfill(5)}" for i in range(1, n_rows + 1)]
genders = np.random.choice(["Male", "Female", "M", "F", np.nan], size=n_rows, p=[0.48, 0.48, 0.01, 0.01, 0.02])
senior_citizen = np.random.choice([0, 1, np.nan], size=n_rows, p=[0.82, 0.16, 0.02])
partner = np.random.choice(["Yes", "No", None], size=n_rows, p=[0.49, 0.49, 0.02])
dependents = np.random.choice(["Yes", "No"], size=n_rows, p=[0.30, 0.70])
tenure = np.random.choice([np.nan, -1, 0] + list(range(1, 73)), size=n_rows, p=[0.02, 0.01, 0.01] + [0.96/72]*72)

df_demographics = pd.DataFrame({
    "customer_id": customer_ids,
    "gender": genders,
    "senior_citizen": senior_citizen,
    "partner": partner,
    "dependents": dependents,
    "tenure": tenure
})

# 2. Generate Raw Customer Services
phone_service = np.random.choice(["Yes", "No"], size=n_rows, p=[0.90, 0.10])
multiple_lines = np.random.choice(["Yes", "No", "No phone service"], size=n_rows, p=[0.42, 0.48, 0.10])
internet_service = np.random.choice(["DSL", "Fiber optic", "No"], size=n_rows, p=[0.35, 0.45, 0.20])
online_security = np.random.choice(["Yes", "No", "No internet service"], size=n_rows, p=[0.28, 0.52, 0.20])
tech_support = np.random.choice(["Yes", "No", "No internet service"], size=n_rows, p=[0.29, 0.51, 0.20])
contract_type = np.random.choice(["Month-to-month", "One year", "Two year"], size=n_rows, p=[0.55, 0.21, 0.24])
paperless_billing = np.random.choice(["Yes", "No"], size=n_rows, p=[0.59, 0.41])
payment_method = np.random.choice(["Electronic check", "Mailed check", "Bank transfer", "Credit card"], size=n_rows, p=[0.34, 0.23, 0.22, 0.21])

df_services = pd.DataFrame({
    "customer_id": customer_ids,
    "phone_service": phone_service,
    "multiple_lines": multiple_lines,
    "internet_service": internet_service,
    "online_security": online_security,
    "tech_support": tech_support,
    "contract_type": contract_type,
    "paperless_billing": paperless_billing,
    "payment_method": payment_method
})

# 3. Generate Raw Billing & Churn Data (with intentional data quality corruptions)
monthly_charges = np.round(np.random.uniform(18.0, 120.0, size=n_rows), 2)
total_charges = monthly_charges * np.abs(tenure + np.random.normal(0, 0.5, size=n_rows))
total_charges_raw = [str(val) if np.random.rand() > 0.03 else " " for val in total_charges]

churn = np.random.choice(["Yes", "No"], size=n_rows, p=[0.27, 0.73])

df_billing = pd.DataFrame({
    "customer_id": customer_ids,
    "monthly_charges": monthly_charges,
    "total_charges": total_charges_raw,
    "churn": churn
})

# Save to data/raw/
df_demographics.to_csv("data/raw/customers_demographics_raw.csv", index=False)
df_services.to_csv("data/raw/customer_services_raw.csv", index=False)
df_billing.to_csv("data/raw/billing_transactions_raw.csv", index=False)

print("SUCCESS: Raw enterprise datasets successfully generated inside data/raw/")