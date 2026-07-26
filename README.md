# Enterprise Telco Customer Churn Intelligence Suite

An end-to-end enterprise Power BI analytics suite, SQL data model, and churn reduction strategy designed for telecommunications.

---

## Project Description
Customer churn represents one of the most critical financial risks for telecommunication providers. This project delivers a comprehensive, end-to-end analytics and data quality platform engineered to predict, analyze, and mitigate subscriber churn. By combining automated Python data engineering pipelines, a robust relational SQL database, and an interactive Power BI reporting suite, this solution transforms raw customer data into executive-level strategic insights.

---

## Project Structure & Architecture

```text
enterprise-data-quality-platform/
│
├── 01_project_management/        # Business requirement documents, data dictionaries, and project charters
├── 02_architecture/              # System architecture and workflow diagrams
├── dataset/                      # Raw and processed CSV data files
├── dashboards/                   # Exported visual charts, correlation matrices, and dashboard previews
├── docs/                         # Extended technical documentation
├── powerbi/                      # Power BI project file (.pbix containing the data model, relationships, and DAX measures)
├── python/                       # Python automation scripts for data generation, profiling, and cleaning
├── sql/                          # Enterprise SQL queries, schemas, and analytical scripts
├── .gitignore                    # Git ignore configurations
├── LICENSE                       # MIT License file
└── README.md                     # Project documentation


Business Problem
Telecommunication providers face high acquisition costs, making subscriber retention vital for long-term profitability. This project solves the challenge of identifying high-risk customer segments early by analyzing usage behavior, contract types, billing patterns, and service calls to optimize retention efforts.

Methodology
Data Engineering & Automation (python/): Built robust Python scripts to ingest raw telemetry and demographic logs, handle missing values, standardize string formatting, and compute data quality flags.

Data Modeling & Storage (sql/): Designed an optimized relational database schema separating transactional fact tables from descriptive dimension tables to ensure high-performance querying.

Business Intelligence & Visualization (powerbi/): Developed an interactive, multi-page dashboard featuring high-level KPIs, churn behavior by contract tier, tenure distributions, and monthly charge correlations.

Installation Guide
Clone the Repository:

Bash
git clone [https://github.com/AnjaliAnalytics/telco-customer-churn-intelligence-suite.git](https://github.com/AnjaliAnalytics/telco-customer-churn-intelligence-suite.git)
Set Up Python Environment:
Install required data libraries:

Bash
pip install pandas numpy sqlalchemy
Open Power BI Dashboard:
Ensure Microsoft Power BI Desktop is installed to view and interact with the .pbix report.

How to Run
Run Data Processing Scripts: Navigate to the python/ folder and execute the data profiling and cleaning scripts to prepare raw datasets.

Execute SQL Analysis: Run the queries inside the sql/ directory against your SQL database environment to extract key business insights.

Explore the Dashboard: Open powerbi/telco_dashboard.pbix in Power BI Desktop to interact with the full relational model, DAX measures, and visual reports.

Results
Identified primary drivers of churn, highlighting that month-to-month contracts and electronic check payment methods correlate with higher cancellation rates.

Built an automated data cleaning workflow that improved overall dataset quality scoring and standardized customer telemetry.

Delivered a 6-page interactive executive dashboard providing visibility into customer tenure cohorts and revenue impact.

Recommendations
Targeted Retention Campaigns: Focus retention discounts and loyalty rewards on customers on month-to-month contracts before they reach their critical tenure drop-off window.

Payment Automation Incentives: Encourage customers using higher-churn manual payment methods to transition to automatic billing options.

Service Quality Monitoring: Proactively address support ticket volume spikes for customers showing high monthly charge profiles.

Future Improvements
Integrate machine learning classification models (e.g., XGBoost or Random Forest) directly into the Python pipeline to predict individual customer churn probability in real time.

Automate scheduled data refreshes using cloud-based data warehouses (such as Snowflake or Azure SQL Database).

Deploy the Power BI dashboard to Power BI Service for automated organizational distribution and scheduled alerts.

Resume Bullet Points
Designed and deployed an end-to-end Telco Churn Intelligence Suite integrating Python, SQL, and Power BI to analyze subscriber retention trends and risk factors.

Developed automated data engineering scripts in Python for data profiling, missing value imputation, and schema standardization.

Authored complex SQL queries and relational database schemas to model customer, billing, and service dimensions.

Built a comprehensive multi-page Power BI dashboard utilizing custom DAX measures and advanced data modeling relationships to deliver executive-level insights.

License
Distributed under the MIT License. See LICENSE for more information.
