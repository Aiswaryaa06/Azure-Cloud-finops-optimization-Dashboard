import pandas as pd
import numpy as np
import os

def run_finops_rules_engine(csv_file='azure_billing_data_v2.csv'):
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found.")
        return

    print("--- STEP 5: FINOPS RULE-BASED OPTIMIZATION ENGINE ---")
    df = pd.read_csv(csv_file)
    
    # Calculate Z-score for cost anomalies
    df['cost_zscore'] = df.groupby('resource_name')['cost'].transform(lambda x: (x - x.mean()) / x.std()).fillna(0)
    
    recommendations = []

    # Aggregate by resource to apply rules based on average behavior
    resource_summary = df.groupby(['resource_name', 'service_name', 'sku_tier']).agg(
        avg_cpu=('cpu_utilization', 'mean'),
        avg_storage=('storage_utilization', 'mean'),
        total_cost=('cost', 'sum'),
        avg_cost=('cost', 'mean'),
        max_zscore=('cost_zscore', 'max')
    ).reset_index()

    for _, row in resource_summary.iterrows():
        # Rule 1: Idle resource
        # If CPU < 10% AND cost is significant
        if 0 < row['avg_cpu'] < 10 and row['total_cost'] > 50:
            recommendations.append({
                'Resource': row['resource_name'],
                'Service': row['service_name'],
                'Issue': 'Idle Resource (CPU < 10%)',
                'Recommendation': 'Deallocate, Terminate, or apply Auto-shutdown scheduling.',
                'Estimated Monthly Savings': round(row['total_cost'] * 0.90, 2) # Assume 90% savings
            })
            continue # Prioritize idle over underutilized
            
        # Rule 2: Underutilized resource
        # If CPU < 30%
        if 10 <= row['avg_cpu'] < 30:
            recommendations.append({
                'Resource': row['resource_name'],
                'Service': row['service_name'],
                'Issue': f"Underutilized (CPU: {row['avg_cpu']:.1f}%)",
                'Recommendation': f"Downsize SKU from {row['sku_tier']} to a lower tier.",
                'Estimated Monthly Savings': round(row['total_cost'] * 0.50, 2) # Assume 50% savings via downsizing
            })

        # Rule 3: Storage waste
        # If storage utilization < 30% for storage accounts
        if row['service_name'] == 'Storage Accounts' and row['avg_storage'] < 30:
            recommendations.append({
                'Resource': row['resource_name'],
                'Service': row['service_name'],
                'Issue': f"Storage Waste (Util: {row['avg_storage']:.1f}%)",
                'Recommendation': 'Move data to cool/archive tier or reduce provisioned capacity.',
                'Estimated Monthly Savings': round(row['total_cost'] * 0.40, 2)
            })

        # Rule 4: Cost anomaly
        if row['max_zscore'] > 3.0:
            recommendations.append({
                'Resource': row['resource_name'],
                'Service': row['service_name'],
                'Issue': 'Cost Anomaly Detected',
                'Recommendation': 'Investigate recent deployments or set up Azure Cost Alerts.',
                'Estimated Monthly Savings': 'Preventative'
            })

    # Convert to DataFrame for nice output
    recs_df = pd.DataFrame(recommendations)
    
    if recs_df.empty:
        print("No optimizations found.")
        return
        
    print("\n[FINOPS RULE LOGIC]")
    print("- Idle Resource: CPU < 10% and high cost. Recommendation: Terminate.")
    print("- Underutilized: CPU < 30%. Recommendation: Downsize SKU.")
    print("- Cost Anomaly: Spike > 3 Std Devs. Recommendation: Investigate & Alert.")
    print("- Storage Waste: Util < 30%. Recommendation: Move to Cool Tier.")
    
    print("\n[OPTIMIZATION RECOMMENDATION TABLE]")
    # Sort by savings where possible
    
    def extract_savings(x):
        return x if isinstance(x, float) else 0.0
        
    recs_df['sort_val'] = recs_df['Estimated Monthly Savings'].apply(extract_savings)
    recs_df = recs_df.sort_values(by='sort_val', ascending=False).drop(columns=['sort_val'])
    
    # Display top 15 recommendations
    print(recs_df.head(15).to_string(index=False))
    
    # Calculate total potential savings
    total_savings = sum(recs_df['Estimated Monthly Savings'].apply(extract_savings))
    print(f"\nTotal Estimated Monthly Savings from Top Recommendations: ${total_savings:,.2f}")
    
    # Save to CSV
    recs_df.to_csv('finops_recommendations_v2.csv', index=False)
    print("Full recommendations saved to 'finops_recommendations_v2.csv'")

if __name__ == "__main__":
    run_finops_rules_engine()
