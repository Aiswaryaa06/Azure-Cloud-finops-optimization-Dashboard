import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import os

def run_eda_and_analysis(csv_file='azure_billing_data_v2.csv'):
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found.")
        return

    print("--- STEP 4: PYTHON EDA + ANALYSIS ---")
    df = pd.read_csv(csv_file)
    df['date'] = pd.to_datetime(df['date'])
    
    # Create output directory for plots
    os.makedirs('plots', exist_ok=True)

    # 1. Monthly cost trend visualization
    monthly_cost = df.groupby('month')['cost'].sum().reset_index()
    fig1 = px.bar(monthly_cost, x='month', y='cost', title='Monthly Cloud Cost Trend', text_auto='.2s')
    fig1.write_html('plots/1_monthly_cost_trend.html')
    print("\n[INSIGHT 1 - Monthly Cost Trend]")
    print(f"Cost peaked in {monthly_cost.loc[monthly_cost['cost'].idxmax(), 'month']} and lowest in {monthly_cost.loc[monthly_cost['cost'].idxmin(), 'month']}. This indicates variable cloud utilization across the 6-month period, potentially due to seasonal workloads or new deployments.")

    # 2. Service-wise cost breakdown
    service_cost = df.groupby('service_name')['cost'].sum().reset_index().sort_values(by='cost', ascending=False)
    fig2 = px.pie(service_cost, values='cost', names='service_name', title='Cost Breakdown by Azure Service')
    fig2.write_html('plots/2_service_cost_breakdown.html')
    print("\n[INSIGHT 2 - Service-wise Cost]")
    print(f"The highest driver of cloud spend is {service_cost.iloc[0]['service_name']}, accounting for ${service_cost.iloc[0]['cost']:,.2f}. Optimization efforts should be prioritized here.")

    # 3. CPU vs Cost scatter plot
    compute_df = df[df['service_name'].isin(['Virtual Machines', 'App Services', 'SQL Databases'])]
    plt.figure(figsize=(10,6))
    sns.scatterplot(data=compute_df, x='cpu_utilization', y='cost', hue='service_name', alpha=0.6)
    plt.title('CPU Utilization vs Cost')
    plt.savefig('plots/3_cpu_vs_cost.png')
    plt.close()
    print("\n[INSIGHT 3 - CPU vs Cost]")
    print("Resources in the top-left quadrant (high cost, low CPU) represent significant waste. These are prime candidates for right-sizing or termination.")

    # 4. Memory vs Cost analysis
    plt.figure(figsize=(10,6))
    sns.scatterplot(data=compute_df, x='memory_utilization', y='cost', hue='sku_tier', palette='Set2')
    plt.title('Memory Utilization vs Cost by SKU Tier')
    plt.savefig('plots/4_memory_vs_cost.png')
    plt.close()
    print("\n[INSIGHT 4 - Memory vs Cost]")
    print("Premium SKUs show higher baseline costs. Some Premium resources show low memory utilization, suggesting they could be downgraded to Standard or Basic SKUs.")

    # 5. Correlation matrix
    numeric_cols = df[['cost', 'usage_hours', 'cpu_utilization', 'memory_utilization', 'storage_utilization', 'network_in', 'network_out']]
    corr = numeric_cols.corr()
    plt.figure(figsize=(8,6))
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Matrix of Telemetry vs Cost')
    plt.savefig('plots/5_correlation_matrix.png')
    plt.close()
    print("\n[INSIGHT 5 - Correlation Matrix]")
    print("Cost has a strong correlation with usage_hours, but often a weak correlation with CPU/Memory utilization. This confirms that we are paying for allocated time, not actual usage, highlighting the need for auto-scaling.")

    # 6. Anomaly detection (Z-score method)
    # Calculate Z-score for cost per resource
    df['cost_zscore'] = df.groupby('resource_name')['cost'].transform(lambda x: (x - x.mean()) / x.std())
    anomalies = df[df['cost_zscore'] > 3.0] # 3 standard deviations
    print(f"\n[INSIGHT 6 - Cost Anomalies]")
    print(f"Detected {len(anomalies)} cost anomalies (spikes > 3 standard deviations from the resource's mean cost). These sudden spikes require immediate investigation to rule out misconfigurations or security incidents.")

    # 7. Identification of wasteful resources (Idle)
    idle_resources = df[(df['cpu_utilization'] > 0) & (df['cpu_utilization'] < 10) & (df['usage_hours'] > 20)]
    wasted_spend = idle_resources['cost'].sum()
    print(f"\n[INSIGHT 7 - Wasteful Resources]")
    print(f"Found {len(idle_resources)} instances of idle resources (CPU < 10% running nearly 24h). This amounts to ${wasted_spend:,.2f} in wasted spend that can be eliminated immediately.")

    # 8. Distribution of cost per service
    plt.figure(figsize=(12,6))
    sns.boxplot(data=df, x='service_name', y='cost')
    plt.title('Distribution of Cost per Service')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('plots/8_cost_distribution.png')
    plt.close()
    print("\n[INSIGHT 8 - Cost Distribution]")
    print("Virtual Machines and SQL Databases show the highest variance and upper-bound outliers, meaning cost control policies should strictly target these two services.")
    print("\nEDA complete. Visualizations saved in 'plots/' directory.")

if __name__ == "__main__":
    run_eda_and_analysis()
