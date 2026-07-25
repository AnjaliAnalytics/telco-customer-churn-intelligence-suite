-- =====================================================================
-- ENTERPRISE SQL MASTER ANALYTICAL SUITE
-- Database: SQLite / MySQL Compatible
-- Description: Progressive queries from Beginner to Advanced Window Functions
-- =====================================================================

-- =====================================================================
-- SECTION 1: BEGINNER FOUNDATIONAL QUERIES (SELECT, WHERE, ORDER BY)
-- =====================================================================

-- 1. Basic Customer Count
-- Business Purpose: Establish baseline active customer population.
SELECT COUNT(*) AS total_customers 
FROM clean_customer_master;

-- 2. Basic Filtering (High Monthly Charges)
-- Business Purpose: Identify high-value tier customers paying over $100/month.
SELECT customer_id, monthly_charges, contract_type 
FROM clean_customer_master 
WHERE monthly_charges > 100.00 
ORDER BY monthly_charges DESC;

-- 3. Multiple Conditions (WHERE & AND)
-- Business Purpose: Target month-to-month senior citizens for retention campaigns.
SELECT customer_id, tenure, monthly_charges 
FROM clean_customer_master 
WHERE contract_type = 'Month-to-month' AND senior_citizen = 1;

-- 4. Pattern Matching (LIKE)
-- Business Purpose: Audit customer IDs matching specific regional prefixes.
SELECT customer_id, gender 
FROM clean_customer_master 
WHERE customer_id LIKE 'CUST-001%';

-- 5. Membership Range Filtering (BETWEEN)
-- Business Purpose: Isolate customers in their first year of tenure (1-12 months).
SELECT customer_id, tenure, churn 
FROM clean_customer_master 
WHERE tenure BETWEEN 1 AND 12;


-- =====================================================================
-- SECTION 2: AGGREGATIONS & GROUPING (GROUP BY, HAVING, SUM, AVG)
-- =====================================================================

-- 6. Average Monthly Charges by Contract Type
-- Business Purpose: Compare revenue yield across different commitment tiers.
SELECT contract_type, ROUND(AVG(monthly_charges), 2) AS avg_monthly_revenue
FROM clean_customer_master
GROUP BY contract_type;

-- 7. Total Lifetime Revenue by Churn Status
-- Business Purpose: Measure total financial loss attributable to churned customers.
SELECT churn, ROUND(SUM(total_charges), 2) AS cumulative_revenue
FROM clean_customer_master
GROUP BY churn;

-- 8. High-Revenue Cohorts (HAVING Clause)
-- Business Purpose: Identify internet service categories generating over $100k total.
SELECT internet_service, COUNT(*) as user_count, ROUND(SUM(total_charges), 2) as total_rev
FROM clean_customer_master
GROUP BY internet_service
HAVING SUM(total_charges) > 100000;

-- 9. Payment Method Breakdown with Churn Rate
-- Business Purpose: Determine which payment gateways suffer from highest customer volume.
SELECT payment_method, COUNT(*) as total_users, SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) as churned_users
FROM clean_customer_master
GROUP BY payment_method
ORDER BY total_users DESC;

-- 10. Multi-dimensional Grouping (Contract & Internet Service)
-- Business Purpose: Evaluate revenue impact of bundling fiber optic with 2-year contracts.
SELECT contract_type, internet_service, ROUND(AVG(monthly_charges), 2) AS avg_rev
FROM clean_customer_master
GROUP BY contract_type, internet_service;


-- =====================================================================
-- SECTION 3: CONDITIONAL LOGIC & CASE STATEMENTS
-- =====================================================================

-- 11. Customer Tenure Segmentation (CASE)
-- Business Purpose: Categorize subscriber lifecycle into Bronze, Silver, Gold, Platinum tiers.
SELECT customer_id, tenure,
    CASE 
        WHEN tenure <= 12 THEN 'New (0-1 Year)'
        WHEN tenure <= 36 THEN 'Established (1-3 Years)'
        ELSE 'Loyal Veteran (3+ Years)'
    END AS tenure_tier
FROM clean_customer_master;

-- 12. Risk Scoring Matrix
-- Business Purpose: Flag accounts at high risk of churning based on contract and payment method.
SELECT customer_id, contract_type, payment_method,
    CASE 
        WHEN contract_type = 'Month-to-month' AND payment_method = 'Electronic check' THEN 'High Risk'
        ELSE 'Low/Moderate Risk'
    END AS churn_risk_flag
FROM clean_customer_master;


-- =====================================================================
-- SECTION 4: SUBQUERIES & COMMON TABLE EXPRESSIONS (CTEs)
-- =====================================================================

-- 13. Subquery: Above-Average Monthly Payers
-- Business Purpose: Identify customers paying higher than the enterprise average monthly charge.
SELECT customer_id, monthly_charges 
FROM clean_customer_master 
WHERE monthly_charges > (SELECT AVG(monthly_charges) FROM clean_customer_master);

-- 14. CTE: Revenue Metrics Aggregation
-- Business Purpose: Structure modular query flow to calculate ARPU (Average Revenue Per User).
WITH aggregated_revenue AS (
    SELECT customer_id, monthly_charges, total_charges
    FROM clean_customer_master
)
SELECT ROUND(AVG(monthly_charges), 2) AS arpu, ROUND(AVG(total_charges), 2) AS avg_lifetime_value
FROM aggregated_revenue;


-- =====================================================================
-- SECTION 5: ADVANCED WINDOW FUNCTIONS & RANKING
-- =====================================================================

-- 15. Ranking Customers by Monthly Charges per Contract Type (RANK / DENSE_RANK)
-- Business Purpose: Find the highest paying customer within each contract tier.
SELECT customer_id, contract_type, monthly_charges,
    RANK() OVER (PARTITION BY contract_type ORDER BY monthly_charges DESC) as revenue_rank
FROM clean_customer_master;

-- 16. Running Totals of Revenue (SUM() OVER)
-- Business Purpose: Calculate cumulative corporate revenue ordered by customer tenure.
SELECT customer_id, tenure, monthly_charges,
    SUM(monthly_charges) OVER (ORDER BY tenure ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) as running_total_revenue
FROM clean_customer_master;


-- =====================================================================
-- SECTION 6: DATA QUALITY, ANOMALY & DUPLICATE AUDITS
-- =====================================================================

-- 17. Duplicate Key Audit
-- Business Purpose: Verify zero duplicate customer IDs exist in the clean analytical layer.
SELECT customer_id, COUNT(*) as record_count
FROM clean_customer_master
GROUP BY customer_id
HAVING COUNT(*) > 1;

-- 18. Data Quality Score Audit
-- Business Purpose: Identify records that fell below 100% data quality standards during ingestion.
SELECT customer_id, data_quality_score
FROM clean_customer_master
WHERE data_quality_score < 100;