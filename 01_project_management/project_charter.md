# Enterprise Data Quality & Customer Analytics Platform: Project Charter

## 1. Business Background
At a high-growth enterprise SaaS/E-commerce organization, customer operations and marketing teams rely heavily on clean, unified data to drive retention, marketing spend, and customer lifetime value (LTV) strategies. However, enterprise data pipelines are prone to "silent failures"—such as duplicate customer profiles, null values in critical demographic fields, currency mismatch errors, and anomalous transaction spikes. When business intelligence reports are built on top of unvalidated raw data, leadership makes multi-million-dollar strategic errors based on skewed metrics. 

## 2. Business Problem
Our primary transaction and customer profile databases suffer from severe data hygiene issues (e.g., missing records, malformed email formats, duplicate customer entries, and orphan transaction logs). Currently, data cleaning happens ad-hoc inside local spreadsheets, leading to inconsistent reporting across departments, wasted marketing campaigns targeting invalid profiles, and an inability to accurately measure true customer churn or retention. Leadership lacks a centralized, trusted data quality and customer analytics platform.

## 3. Objectives
*   **Automate Data Stewardship:** Build a repeatable, programmatic data validation and anomaly detection pipeline using Python and SQL to flag and remediate data quality issues before they hit reporting layers.
*   **Establish a Single Source of Truth:** Transform messy raw data into a clean, star-schema relational model stored in a structured environment.
*   **Deliver Actionable Customer Insights:** Develop an interactive Power BI dashboard and executive KPI report to track customer behavior, retention cohorts, and data pipeline health.

## 4. Stakeholders
*   **Project Sponsor:** VP of Data & Analytics (Defines strategic direction and resource allocation).
*   **Primary Consumers:** Head of Customer Success & Director of Growth Marketing (Consume dashboards to drive retention and campaign targeting).
*   **Technical Partner / Data Engineering:** Senior Data Engineer (Consulted on pipeline architecture and data warehouse best practices—simulated by you).
*   **Project Owner / Lead Analyst:** You (Executing end-to-end delivery).

## 5. Business Questions
1. What is our current customer churn rate, and how does data quality degradation impact our ability to segment churned users accurately?
2. Which customer segments generate the highest lifetime value (LTV), and how do data anomalies (e.g., duplicate orders) distort these calculations?
3. What are the most frequent data quality bottlenecks in our ingestion pipeline (e.g., missing postal codes, invalid timestamps, negative transaction amounts)?
4. How does customer acquisition channel performance shift when cleaned data is applied versus raw unvalidated data?

## 6. KPIs (Key Performance Indicators)
*   **Data Health Index (DHI):** Percentage of records passing automated validation rules (Target: >98%).
*   **Customer Retention Rate (CRR):** Percentage of active customers retained over a rolling 30-day window.
*   **Average Order Value (AOV) Accuracy:** Variance between raw calculated AOV and post-cleaned anomaly-free AOV.
*   **Data Pipeline Latency / Error Rate:** Frequency of unhandled nulls or structural schema breaks per ingestion batch.

## 7. Success Metrics
*   Successfully flag, isolate, and log 100% of injected data anomalies (nulls, duplicates, outliers) during the validation phase.
*   Reduce reporting discrepancies between finance and marketing dashboards to 0%.
*   Deliver a fully interactive Power BI executive dashboard with sub-second visual load times and verified data lineage.

## 8. Expected Deliverables
*   **Phase 1:** Completed Project Charter & Data Architecture Blueprint.
*   **Phase 2:** Raw transactional and customer datasets + automated SQLite/PostgreSQL database setup.
*   **Phase 3:** Python (Pandas) Data Cleaning, Validation, and Anomaly Detection script suite with automated logging.
*   **Phase 4:** Advanced SQL transformation scripts creating clean dimension and fact tables (Star Schema).
*   **Phase 5:** Advanced Excel analytical model incorporating financial sensitivity analysis and KPI scorecards.
*   **Phase 6:** Power BI Executive Dashboard & Technical Documentation (`README.md`, GitHub portfolio layout).

## 9. Project Timeline
*   **Week 1:** Scope, Architecture, and Data Ingestion (Phases 1 & 2)
*   **Week 2:** Data Quality, Validation, and Anomaly Detection via Python (Phase 3)
*   **Week 3:** SQL Data Modeling and Transformations (Phase 4)
*   **Week 4:** Advanced Excel Modeling & Power BI Dashboard Development (Phases 5 & 6)
*   **Week 5:** Portfolio Polish, Documentation, and GitHub Deployment

## 10. Assumptions
*   The raw dataset accurately mimics real-world enterprise transactional anomalies (missing values, typos, duplicate keys).
*   Tools used (Python, SQLite/PostgreSQL, Power BI, Excel) will run locally with open-source/community licenses.
*   Stakeholder requirements will remain stable throughout the 5-week build lifecycle.

## 11. Risks
*   *Risk 1:* Over-engineering the anomaly detection script, leading to project delays.
    *   *Mitigation:* Stick to standard statistical z-score and IQR thresholds for anomaly detection rather than complex machine learning models.
*   *Risk 2:* Messy data schemas breaking downstream SQL joins.
    *   *Mitigation:* Enforce strict data validation checkpoints in Python *before* writing to SQL.

## 12. Project Scope
*   End-to-end data processing for a retail/SaaS customer and transactional dataset (~50,000 to 100,000 records).
*   Implementation of programmatic data cleaning, anomaly flags, star-schema modeling, and interactive reporting.

## 13. Out of Scope
*   Real-time streaming data ingestion (Kafka/Flink setups; this project focuses on batch processing).
*   Production cloud deployment on AWS/GCP infrastructure (Local enterprise simulation via Git, Python, and local databases).
*   Machine learning predictive churn modeling (Focus is descriptive and diagnostic analytics, not predictive ML).

## 14. Acceptance Criteria
*   Project is fully version-controlled on GitHub with clean commit history.
*   All Python code adheres to PEP8 standards with comprehensive docstrings.
*   SQL queries are optimized and formatted cleanly.
*   Power BI dashboard is fully functional, dynamic, and accessible without broken filters.