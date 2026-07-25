# Enterprise Data Dictionary & Governance Specification
**Project:** Telco Customer Churn & Billing Platform  
**Version:** 1.0  
**Classification:** Internal / Enterprise Data Governance  

---

## 1. Table: `customers_demographics`
*Description: Stores core customer profile metadata, account tenure, and demographic attributes.*

| Column Name | Description | Business Meaning | Data Type | Example Value | Allowed Values | Primary Key | Foreign Key | Possible Data Quality Issues | Validation Rules | Importance |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `customer_id` | Unique alphanumeric identifier for each customer account. | The foundational key tracking a distinct subscriber lifecycle. | VARCHAR | `CUST-00123` | Alphanumeric string starting with `CUST-` | **Yes** | No | Missing IDs, duplicate entries, whitespace padding. | Must not be null or blank; regex pattern match `^CUST-\d{5}$`. | **Critical** |
| `gender` | Recorded gender identity of the subscriber. | Used for demographic segmentation and cohort behavior analysis. | VARCHAR | `Female` | `Male`, `Female`, `M`, `F`, `Null` | No | No | Inconsistent naming conventions (`M`/`Male`), missing values, case sensitivity. | Standardize to `Male`, `Female`, or explicit `Unknown`. | **Medium** |
| `senior_citizen` | Binary indicator for senior citizen status. | Identifies customers aged 65 or older for specialized senior pricing or support tiers. | INT | `0` | `0`, `1`, `Null` | No | No | Unexpected floating-point conversions, missing flags. | Must be strictly integer `0` (No) or `1` (Yes). | **Low** |
| `partner` | Indicates whether the customer has a registered spouse or partner. | Evaluates household account bundling and retention impact. | VARCHAR | `Yes` | `Yes`, `No`, `Null` | No | No | Blank spaces, lowercase variants (`yes`, `no`). | Must be restricted to `Yes` or `No`. | **Low** |
| `dependents` | Indicates whether the customer has financial dependents. | Assesses family tier usage patterns and price sensitivity. | VARCHAR | `No` | `Yes`, `No` | No | No | Unpopulated fields. | Must be restricted to `Yes` or `No`. | **Low** |
| `tenure` | Number of months the customer has stayed with the company. | Core metric for customer loyalty, lifetime value (LTV), and churn probability. | INT | `24` | Integers `>= 0`, `Null` | No | No | Negative numbers (`-1`), unvalidated nulls, extreme outliers (`> 120` months). | Must be a non-negative integer ($\ge 0$). | **Critical** |

---

## 2. Table: `customer_services`
*Description: Details the specific telecommunication services, support packages, and billing mechanisms subscribed to by the user.*

| Column Name | Description | Business Meaning | Data Type | Example Value | Allowed Values | Primary Key | Foreign Key | Possible Data Quality Issues | Validation Rules | Importance |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `customer_id` | Alphanumeric customer account identifier. | Foreign key linking services back to the master demographic profile. | VARCHAR | `CUST-00123` | Valid existing `customer_id` | No | **Yes** (`customers_demographics.customer_id`) | Orphan records, mismatched IDs across tables. | Must exist in `customers_demographics` table (Referential Integrity). | **Critical** |
| `phone_service` | Indicates active home phone line subscription. | Basic utility tracking. | VARCHAR | `Yes` | `Yes`, `No` | No | No | Null values, rogue strings. | Must be `Yes` or `No`. | **Medium** |
| `multiple_lines` | Status of multiple telephone lines. | Upsell indicator. | VARCHAR | `No` | `Yes`, `No`, `No phone service` | No | No | Logical contradiction if `phone_service` is `No`. | If `phone_service` = `No`, must be `No phone service`. | **Medium** |
| `internet_service` | Provider technology type for internet connectivity. | Core driver of average revenue per user (ARPU) and service quality. | VARCHAR | `Fiber optic` | `DSL`, `Fiber optic`, `No` | No | No | Typo errors, unmapped categories. | Must match predefined broadband categories. | **High** |
| `online_security` | Add-on network security package status. | Retention feature preventing malware/breach churn. | VARCHAR | `No` | `Yes`, `No`, `No internet service` | No | No | Dependency mismatch with `internet_service`. | If `internet_service` = `No`, must be `No internet service`. | **Medium** |
| `tech_support` | Premium priority technical support add-on status. | High-support subscription tier metric. | VARCHAR | `Yes` | `Yes`, `No`, `No internet service` | No | No | Dependency mismatch. | If `internet_service` = `No`, must be `No internet service`. | **Medium** |
| `contract_type` | Customer billing commitment duration. | Primary predictor of customer churn propensity (Month-to-month vs. Annual). | VARCHAR | `Month-to-month` | `Month-to-month`, `One year`, `Two year` | No | No | Truncated strings, leading/trailing whitespace. | Must strictly equal one of the three contract tiers. | **Critical** |
| `paperless_billing` | Indicates if bills are delivered via digital channels. | Operational cost efficiency indicator. | VARCHAR | `Yes` | `Yes`, `No` | No | No | Null entries. | Must be `Yes` or `No`. | **Low** |
| `payment_method` | Automated financial mechanism used for invoicing. | Correlates heavily with churn behavior (e.g., Electronic check vs. Credit card auto-pay). | VARCHAR | `Electronic check` | `Electronic check`, `Mailed check`, `Bank transfer`, `Credit card` | No | No | Inconsistent naming strings across legacy systems. | Must match authorized enterprise payment gateways. | **High** |

---

## 3. Table: `billing_transactions`
*Description: Financial ledger capturing monthly recurring charges, cumulative historical revenue, and account churn status.*

| Column Name | Description | Business Meaning | Data Type | Example Value | Allowed Values | Primary Key | Foreign Key | Possible Data Quality Issues | Validation Rules | Importance |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `customer_id` | Alphanumeric customer account identifier. | Foreign key linking financial ledgers to the subscriber. | VARCHAR | `CUST-00123` | Valid existing `customer_id` | No | **Yes** (`customers_demographics.customer_id`) | Orphan records, missing foreign keys. | Must exist in `customers_demographics` table. | **Critical** |
| `monthly_charges` | The amount billed to the customer each month. | Core revenue generation metric (MRR / ARPU input). | FLOAT | `75.50` | Numeric values `> 0.00` | No | No | Negative charges, zero charges for active accounts, type mismatches. | Must be a positive floating-point number. | **Critical** |
| `total_charges` | Cumulative historical charges billed to the customer. | Lifetime customer revenue footprint. | FLOAT (parsed from VARCHAR) | `1812.00` | Numeric values `>= 0.00`, or `Null` (for new accounts) | No | No | **Severe Issue:** Blank spaces (` `) masquerading as missing data, malformed string conversions, calculation discrepancies vs (`tenure * monthly_charges`). | Must be castable to float; must be $\ge 0$. If tenure is 0, total charges should equal 0. | **Critical** |
| `churn` | Binary target label tracking account termination. | Primary business outcome metric for predictive modeling and retention strategies. | VARCHAR | `Yes` | `Yes`, `No` | No | No | Case inconsistencies (`yes`, `YES`, `No`), missing outcome labels. | Must strictly be `Yes` or `No`. | **Critical** |

---

## 4. Data Governance & Maintenance Policy
1. **Ownership:** The Data Engineering team owns pipeline schema definitions; the Business Analytics team owns definitions of derived metrics (e.g., ARPU, Churn Rate).
2. **Change Management:** Any modification to column types or allowable values requires a formal pull request review and sign-off in the version control repository.
3. **Data Quality SLA:** Automated validation scripts must run upon every ingestion cycle to flag anomalies violating the rules defined in this dictionary.