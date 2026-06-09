# Azure Cloud Cost Optimization & FinOps Analytics Dashboard ☁️💸

![Azure](https://img.shields.io/badge/azure-%230072C6.svg?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)
![Power Bi](https://img.shields.io/badge/power_bi-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

## 📌 Project Overview
This project is an end-to-end data engineering and analytics portfolio project simulating a real-world **Microsoft Azure FinOps** (Cloud Financial Management) environment. The system generates realistic Azure billing telemetry, loads it into a relational database, performs Exploratory Data Analysis (EDA), applies a custom Python-based FinOps rule engine to identify wasted spend, and provides the architecture for a comprehensive Power BI dashboard.

## 🎯 Problem Statement
Cloud waste is a massive problem. Companies often over-provision resources, leave development servers running over the weekend, and fail to utilize cloud discounting mechanisms. This project solves this by automatically identifying:
- Idle and underutilized resources.
- Cost anomalies (sudden spikes in billing).
- Storage waste and inefficient SKU deployments.

## 🛠️ Tech Stack
- **Data Generation:** Python (`pandas`, `numpy`, `uuid`)
- **Database Layer:** SQLite & SQL (DDL, Aggregations, CTEs)
- **Analytics & ML:** Python (`seaborn`, `plotly`, `scipy` for Z-score anomaly detection)
- **Visualization:** Power BI (DAX, Data Modeling)

## 🗂️ Dataset Description
The Python script `01_generate_data.py` synthetically generates over 6,000 rows of granular cloud consumption telemetry.
Key features include:
- `subscription_id`, `resource_group`, `service_name` (VMs, App Services, SQL, etc.)
- `sku_tier` (Basic, Standard, Premium) with dynamic cost multipliers.
- Hardware telemetry: `cpu_utilization`, `memory_utilization`, `storage_utilization`.
- Edge cases injected: Cost spikes (anomalies) and idle resources (low CPU, high cost).

## 🧠 Azure FinOps Concepts Applied
1. **Cost Visibility:** Tracking costs by Subscription, Resource Group, and Tags.
2. **Resource Efficiency:** Measuring `Efficiency Score` (CPU/Cost ratio).
3. **Waste Reduction:** Identifying zombie/idle resources for immediate termination.
4. **Right-Sizing:** Downgrading underutilized SKUs to cheaper tiers.
5. **Anomaly Detection:** Flagging unexpected cost spikes for immediate investigation.

## 🚀 Methodology

1. **Synthetic Data Generation:** Generated realistic consumption patterns with regional pricing logic and intentional anomalies.
2. **Database Design:** Created a relational schema and loaded the CSV into SQLite.
3. **SQL Analytics:** Wrote advanced SQL queries (using CTEs and `HAVING` clauses) to identify top cost drivers and inefficiencies.
4. **Python EDA:** Visualized usage patterns and correlated hardware metrics against billing costs.
5. **Rule-Based Engine:** Built a Python engine to flag resources violating FinOps thresholds (e.g., CPU < 10% = Terminate).
6. **Dashboard Specifications:** Outlined DAX measures and Power BI visuals for executive reporting.


## Dataset
- 6,500 synthetic billing records
- 5 Azure services: VMs, SQL, App Services, Storage, Functions
- 4 regions: East US, West Europe, Southeast Asia, Central India
- Full year 2024 (Jan–Dec)
- Realistic cost distribution with injected anomalies

## 💡 Key Insights & Business Impact
- **Discovered Waste:** Detected ~20% of cloud spend associated with idle/zombie Virtual Machines.
- **Downsizing Opportunity:** Found numerous Premium SKUs running at <30% memory utilization.
- **Storage Optimization:** Flagged Hot Tier storage accounts that can be moved to Cool/Archive tiers.
- **Estimated Savings:** The FinOps rule engine outputs an automated `finops_recommendations.csv` that provides exact dollar amounts for potential monthly savings.

## 📁 Repository Structure
- `01_generate_data.py` - Script to generate synthetic dataset.
- `02_database_schema.sql` - SQL DDL commands.
- `03_load_to_sqlite.py` - Python data ingestion script.
- `04_sql_analytics.sql` - Complex SQL queries for FinOps analysis.
- `05_eda_and_analysis.py` - Exploratory data analysis & charting.
- `06_finops_rules_engine.py` - Python optimization recommendation script.
- `07_power_bi_specifications.md` - Dashboard layout and DAX guide.
- `business_insights.md` - Executive summary for stakeholders.

#ScreenShots
PAGE-1:
- Total spend KPIs with month-over-month comparison
- Monthly cost trend with anomaly threshold line
- Cost breakdown by Azure service and region
- Top 10 most expensive resources
<img width="1177" height="738" alt="image" src="https://github.com/user-attachments/assets/8bc388ec-ad5e-4e40-9197-16699997d6d4" />

PAGE-2:
- CPU vs Cost scatter plot identifying waste zones
- Underutilized and idle resource analysis
- Storage utilization by service
- Conditional formatted resource status table
<img width="1170" height="731" alt="image" src="https://github.com/user-attachments/assets/2de9681b-feb6-4405-b90e-b45b2fa17544" />

PAGE-3:
- Rule-based optimization engine
- Actionable recommendation table per resource
- Estimated monthly savings quantification
- Savings breakdown by issue type and service
<img width="1135" height="713" alt="image" src="https://github.com/user-attachments/assets/e3489ace-dca8-4208-961f-1ae98402f5b8" />

## 👨‍💻 How to Run This Project
1. Clone this repository.
2. Install dependencies: `pip install pandas numpy matplotlib seaborn plotly`
3. Run the data generator: `python 01_generate_data.py`
4. Load the database: `python 03_load_to_sqlite.py`
5. Run the analytics scripts: `python 05_eda_and_analysis.py` and `python 06_finops_rules_engine.py`
6. Open Power BI, connect to `azure_billing_data.csv`, and build the dashboard using `07_power_bi_specifications.md`.
