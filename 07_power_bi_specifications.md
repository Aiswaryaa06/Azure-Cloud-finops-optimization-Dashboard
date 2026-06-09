# Azure Cloud Cost Optimization Power BI Dashboard Specification

This document provides the blueprint for building the Power BI dashboard (`.pbix`) using the generated `azure_billing_data.csv` dataset.

## Data Model Preparation
1. Import `azure_billing_data.csv` and `finops_recommendations.csv` into Power BI Desktop.
2. Ensure data types are correct (e.g., `cost` as Decimal Number, `date` as Date).

## DAX Measures
Create the following DAX measures in your `azure_billing_data` table:

```dax
Total Cost = SUM(azure_billing_data[cost])

Average Cost = AVERAGE(azure_billing_data[cost])

Efficiency Score = 
    AVERAGEX(
        FILTER(azure_billing_data, azure_billing_data[efficiency_score] > 0), 
        azure_billing_data[efficiency_score]
    )

Idle Resource Count = 
    CALCULATE(
        DISTINCTCOUNT(azure_billing_data[resource_name]), 
        azure_billing_data[is_idle] = 1
    )

Savings Potential = SUM(finops_recommendations[Estimated Monthly Savings])

Waste Percentage = 
    DIVIDE([Savings Potential], [Total Cost], 0)
```

---

## Dashboard Layout Specification

### PAGE 1: EXECUTIVE OVERVIEW
**Goal:** High-level summary of cloud spend for directors and executives.
- **Card Visual 1:** `Total Cost`
- **Card Visual 2:** `Average Cost` (Per day or month)
- **Line Chart:** `Monthly cost trend`
  - *Axis:* `date` (Hierarchy: Year/Month)
  - *Values:* `Total Cost`
- **Donut Chart:** `Cost by service`
  - *Legend:* `service_name`
  - *Values:* `Total Cost`
- **Filled Map (or Bar Chart):** `Cost by region`
  - *Location:* `region`
  - *Values:* `Total Cost`
- **Slicer:** `subscription_id` and `resource_group`

### PAGE 2: RESOURCE OPTIMIZATION
**Goal:** Identify inefficient resources for engineering teams.
- **Scatter Plot:** `CPU vs Cost`
  - *X-Axis:* `cpu_utilization` (Average)
  - *Y-Axis:* `cost` (Sum)
  - *Legend:* `service_name`
  - *Details:* `resource_name`
- **Table/Matrix:** `Underutilized resources table`
  - *Columns:* `resource_name`, `service_name`, `sku_tier`, Average `cpu_utilization`, `Total Cost`.
  - *Filter:* Show resources with CPU < 30%.
- **Bar Chart:** `Efficiency ranking`
  - *Axis:* `resource_name`
  - *Values:* `Efficiency Score`
  - *Filter:* Top N filter showing the top 10 most efficient vs bottom 10 least efficient.

### PAGE 3: COST ANOMALY MONITORING
**Goal:** Detect sudden spikes in cloud spend.
- **Line Chart (Area):** `Cost spike timeline`
  - *Axis:* `date`
  - *Values:* `Total Cost`
  - *Legend:* `resource_group`
  - *Analytics Tab:* Add an Anomaly Detection line (if using Power BI's built-in AI visual) or a trendline.
- **Table:** `Anomaly table`
  - Use data filtered by the `cost_zscore` > 3 (from the Python engine or calculated in DAX).
  - *Columns:* `date`, `resource_name`, `service_name`, `cost`.
- **Decomposition Tree:** `Service Breakdown`
  - *Analyze:* `Total Cost`
  - *Explain By:* `subscription_id` -> `resource_group` -> `service_name` -> `resource_name`

### PAGE 4: FINOPS SAVINGS RECOMMENDATIONS
**Goal:** Actionable plan for cloud architects to reduce the bill.
- **Card Visual:** `Savings Potential` (Formatted as Currency)
- **Card Visual:** `Idle Resource Count`
- **Table:** `Waste List / Savings Estimate Table`
  - Source: `finops_recommendations` table.
  - *Columns:* `Resource`, `Issue`, `Recommendation`, `Estimated Monthly Savings`.
  - Apply Conditional Formatting (Data Bars) to the Savings column.
- **Text Box (Optimization Suggestions):**
  - "1. Delete unattached IPs and idle VMs."
  - "2. Setup auto-scaling for App Services."
  - "3. Migrate old snapshots to Archive storage."
