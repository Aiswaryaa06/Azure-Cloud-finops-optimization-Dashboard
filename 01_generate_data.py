import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import uuid

def generate_azure_billing_data(num_rows=6500):
    np.random.seed(42)
    random.seed(42)

    subscriptions = [f"sub-{str(uuid.uuid4())[:8]}" for _ in range(3)]
    resource_groups = ['RG-Core-Infra', 'RG-Web-App', 'RG-Data-Analytics', 'RG-DevOps']
    services = ['Virtual Machines', 'Storage Accounts', 'SQL Databases', 'App Services', 'Azure Functions']
    regions = ['East US', 'West Europe', 'Southeast Asia', 'Central India']
    sku_tiers = ['Basic', 'Standard', 'Premium']

    base_cost_rates = {
        'Virtual Machines':  {'Basic': 0.50,  'Standard': 1.50,  'Premium': 4.50},
        'Storage Accounts':  {'Basic': 0.10,  'Standard': 0.30,  'Premium': 0.80},
        'SQL Databases':     {'Basic': 1.00,  'Standard': 3.00,  'Premium': 9.00},
        'App Services':      {'Basic': 0.50,  'Standard': 1.20,  'Premium': 3.50},
        'Azure Functions':   {'Basic': 0.05,  'Standard': 0.10,  'Premium': 0.30}
    }

    region_multiplier = {
        'East US':        1.00,
        'West Europe':    1.10,
        'Southeast Asia': 1.05,
        'Central India':  0.95
    }

    # Full year 2024 — fixes the monthly trend gap
    start_date = datetime(2024, 1, 1)
    end_date   = datetime(2024, 12, 31)
    total_days = (end_date - start_date).days

    num_resources = 150
    resources = []

    idle_count          = int(num_resources * 0.05)
    underutilized_count = int(num_resources * 0.25)
    healthy_count       = num_resources - idle_count - underutilized_count

    profiles = (
        ['idle']          * idle_count +
        ['underutilized'] * underutilized_count +
        ['healthy']       * healthy_count
    )
    random.shuffle(profiles)

    for i in range(num_resources):
        svc     = random.choice(services)
        profile = profiles[i]
        resources.append({
            'resource_name':   f"res-{svc[:3].lower()}-{str(uuid.uuid4())[:6]}",
            'service_name':    svc,
            'subscription_id': random.choice(subscriptions),
            'resource_group':  random.choice(resource_groups),
            'region':          random.choice(regions),
            'sku_tier':        random.choice(sku_tiers),
            'profile':         profile
        })

    print(f"Generating {num_rows} rows...")

    data = []

    for _ in range(num_rows):
        res     = random.choice(resources)
        profile = res['profile']
        svc     = res['service_name']

        record_date = start_date + timedelta(days=random.randint(0, total_days))

        # CPU — strictly 0-100
        if profile == 'idle':
            cpu         = int(np.random.uniform(2, 9))
            usage_hours = 24.0
        elif profile == 'underutilized':
            cpu         = int(np.random.uniform(10, 29))
            usage_hours = round(np.random.uniform(12, 24), 2)
        else:
            cpu         = int(np.random.uniform(30, 95))
            usage_hours = round(np.random.uniform(4, 24), 2)

        # Memory — strictly 0-100
        if profile == 'idle':
            memory = int(np.random.uniform(5, 18))
        elif profile == 'underutilized':
            memory = int(np.random.uniform(15, 40))
        else:
            memory = int(np.random.uniform(35, 90))

        # Storage — all services have non-zero values
        storage_ranges = {
            'Storage Accounts': (60, 95),
            'SQL Databases':    (40, 80),
            'Virtual Machines': (30, 70),
            'App Services':     (20, 50),
            'Azure Functions':  (10, 30),
        }
        lo, hi  = storage_ranges.get(svc, (10, 50))
        storage = int(np.random.uniform(lo, hi))

        network_in  = round(np.random.uniform(0.1, 500), 2)
        network_out = round(np.random.uniform(0.1, 500), 2)

        base_rate = base_cost_rates[svc][res['sku_tier']]
        reg_mult  = region_multiplier[res['region']]
        cost      = base_rate * usage_hours * reg_mult

        # Inject anomalies (~4% of rows)
        if random.random() < 0.04:
            cost = cost * random.uniform(3, 8)

        data.append([
            record_date.strftime("%Y-%m-%d"),
            res['subscription_id'],
            res['resource_group'],
            res['resource_name'],
            svc,
            res['region'],
            res['sku_tier'],
            round(cost, 2),
            usage_hours,
            cpu,
            memory,
            storage,
            network_in,
            network_out
        ])

    columns = [
        'date', 'subscription_id', 'resource_group', 'resource_name',
        'service_name', 'region', 'sku_tier', 'cost', 'usage_hours',
        'cpu_utilization', 'memory_utilization', 'storage_utilization',
        'network_in', 'network_out'
    ]
    df = pd.DataFrame(data, columns=columns)

    # Safety clip
    df['cpu_utilization']     = df['cpu_utilization'].clip(0, 100)
    df['memory_utilization']  = df['memory_utilization'].clip(0, 100)
    df['storage_utilization'] = df['storage_utilization'].clip(0, 100)

    # Derived columns
    df['date']  = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.to_period('M').astype(str)

    df['cost_per_hour'] = np.where(
        df['usage_hours'] > 0,
        round(df['cost'] / df['usage_hours'], 2),
        0
    )

    df['efficiency_score'] = np.where(
        (df['cost'] > 0) & (df['cpu_utilization'] > 0),
        round(df['cpu_utilization'] / df['cost'], 2),
        0
    )

    df['is_idle'] = (
        (df['cpu_utilization'] > 0) &
        (df['cpu_utilization'] < 10)
    ).astype(int)

    df = df.sort_values('date').reset_index(drop=True)

    output_file = 'azure_billing_data.csv'
    df.to_csv(output_file, index=False)

    # Validation
    print("\n" + "="*50)
    print("VALIDATION REPORT")
    print("="*50)
    print(f"Total rows:            {len(df)}")
    print(f"Date range:            {df['date'].min().date()} → {df['date'].max().date()}")
    print(f"Months covered:        {df['month'].nunique()}")
    print(f"Total cost:            ${df['cost'].sum():,.2f}")
    print(f"CPU max:               {df['cpu_utilization'].max()}")
    print(f"Memory max:            {df['memory_utilization'].max()}")
    print(f"Storage max:           {df['storage_utilization'].max()}")
    idle  = len(df[df['cpu_utilization'] < 10])
    under = len(df[(df['cpu_utilization'] >= 10) & (df['cpu_utilization'] < 30)])
    print(f"Idle rows:             {idle} ({idle/len(df)*100:.1f}%)")
    print(f"Underutilized rows:    {under} ({under/len(df)*100:.1f}%)")
    print(f"Saved to:              {output_file}")
    print("="*50)
    print("✅ Import azure_billing_data.csv into Power BI and Refresh")

if __name__ == "__main__":
    generate_azure_billing_data(num_rows=6500)