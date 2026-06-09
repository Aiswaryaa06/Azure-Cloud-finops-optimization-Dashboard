-- 04_sql_analytics.sql
-- Run these queries against the azure_finops.db (SQLite)

-- 1. Total cost by service
SELECT 
    service_name, 
    ROUND(SUM(cost), 2) AS total_cost
FROM azure_billing_data
GROUP BY service_name
ORDER BY total_cost DESC;

-- 2. Total cost by region
SELECT 
    region, 
    ROUND(SUM(cost), 2) AS total_cost
FROM azure_billing_data
GROUP BY region
ORDER BY total_cost DESC;

-- 3. Monthly cost trends
SELECT 
    month, 
    ROUND(SUM(cost), 2) AS total_monthly_cost
FROM azure_billing_data
GROUP BY month
ORDER BY month ASC;

-- 4. Top 10 expensive resources
SELECT 
    resource_name, 
    service_name, 
    resource_group,
    ROUND(SUM(cost), 2) AS total_resource_cost
FROM azure_billing_data
GROUP BY resource_name, service_name, resource_group
ORDER BY total_resource_cost DESC
LIMIT 10;

-- 5. Underutilized resources (CPU < 20%)
-- Identifies compute resources with low average CPU utilization
SELECT 
    resource_name,
    service_name,
    ROUND(AVG(cpu_utilization), 2) as avg_cpu,
    ROUND(SUM(cost), 2) as total_cost
FROM azure_billing_data
WHERE service_name IN ('Virtual Machines', 'App Services', 'SQL Databases')
GROUP BY resource_name, service_name
HAVING avg_cpu < 20.0 AND avg_cpu > 0
ORDER BY total_cost DESC;

-- 6. Idle resources (CPU < 10%)
SELECT 
    resource_name,
    service_name,
    ROUND(AVG(cpu_utilization), 2) as avg_cpu,
    ROUND(SUM(cost), 2) as total_wasted_cost
FROM azure_billing_data
WHERE service_name IN ('Virtual Machines', 'App Services')
GROUP BY resource_name, service_name
HAVING avg_cpu < 10.0 AND avg_cpu > 0
ORDER BY total_wasted_cost DESC;

-- 7. Cost anomalies (spikes above normal)
-- Using CTE to find average daily cost per resource, then identify days > 2x average
WITH ResourceAvgCost AS (
    SELECT 
        resource_name, 
        AVG(cost) as avg_daily_cost
    FROM azure_billing_data
    GROUP BY resource_name
)
SELECT 
    a.date,
    a.resource_name,
    a.service_name,
    a.cost AS spiked_cost,
    ROUND(r.avg_daily_cost, 2) AS avg_daily_cost,
    ROUND(a.cost / r.avg_daily_cost, 2) AS spike_multiplier
FROM azure_billing_data a
JOIN ResourceAvgCost r ON a.resource_name = r.resource_name
WHERE a.cost > (r.avg_daily_cost * 2) 
  AND a.cost > 10 -- filter out micro-costs where a 2x spike is irrelevant
ORDER BY spike_multiplier DESC;

-- 8. Efficiency ranking of resources (Higher efficiency score is better)
SELECT 
    resource_name,
    service_name,
    ROUND(AVG(efficiency_score), 2) as avg_efficiency
FROM azure_billing_data
WHERE service_name IN ('Virtual Machines', 'App Services', 'SQL Databases')
GROUP BY resource_name, service_name
HAVING avg_efficiency > 0
ORDER BY avg_efficiency DESC;

-- 9. Cost by subscription
SELECT 
    subscription_id, 
    ROUND(SUM(cost), 2) AS total_cost
FROM azure_billing_data
GROUP BY subscription_id
ORDER BY total_cost DESC;

-- 10. Cost by resource group
SELECT 
    resource_group, 
    ROUND(SUM(cost), 2) AS total_cost
FROM azure_billing_data
GROUP BY resource_group
ORDER BY total_cost DESC;
