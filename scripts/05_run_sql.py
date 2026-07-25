import sqlite3
import pandas as pd

conn = sqlite3.connect("data/enterprise_data.db")

# Example: Run query #6 (Average monthly charges by contract type)
query = """
SELECT contract_type, ROUND(AVG(monthly_charges), 2) AS avg_monthly_revenue, COUNT(*) as customer_count
FROM clean_customer_master
GROUP BY contract_type;
"""

df_result = pd.read_sql(query, conn)
print(df_result)
conn.close()