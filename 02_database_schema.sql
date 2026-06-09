-- 02_database_schema.sql
-- Create the main table for Azure billing data

DROP TABLE IF EXISTS azure_billing_data;

CREATE TABLE azure_billing_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE NOT NULL,
    subscription_id TEXT NOT NULL,
    resource_group TEXT NOT NULL,
    resource_name TEXT NOT NULL,
    service_name TEXT NOT NULL,
    region TEXT NOT NULL,
    sku_tier TEXT NOT NULL,
    cost REAL NOT NULL,
    usage_hours REAL NOT NULL,
    cpu_utilization REAL,
    memory_utilization REAL,
    storage_utilization REAL,
    network_in REAL,
    network_out REAL,
    -- Derived columns (these can also be generated on the fly using Views)
    month TEXT,
    cost_per_hour REAL,
    efficiency_score REAL,
    is_idle INTEGER
);

-- Note: In a real-world scenario, if the raw data didn't have month, cost_per_hour, 
-- and efficiency_score, we could generate them via a View like below:
/*
CREATE VIEW vw_azure_billing_enriched AS
SELECT 
    *,
    strftime('%Y-%m', date) as calculated_month,
    CASE WHEN usage_hours > 0 THEN cost / usage_hours ELSE 0 END as calculated_cost_per_hour,
    CASE WHEN cost > 0 AND cpu_utilization > 0 THEN cpu_utilization / cost ELSE 0 END as calculated_efficiency_score
FROM azure_billing_data;
*/
