import sqlite3
import pandas as pd
import os

def load_data_to_sqlite(csv_file='azure_billing_data_v2.csv', db_file='azure_finops.db'):
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found. Please run 01_generate_data.py first.")
        return

    print(f"Loading data from {csv_file} into {db_file}...")
    
    # Connect to SQLite (this creates the file if it doesn't exist)
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()

    # Read the schema file and execute it to ensure structured creation
    schema_file = '02_database_schema.sql'
    if os.path.exists(schema_file):
        with open(schema_file, 'r') as f:
            schema_script = f.read()
            cursor.executescript(schema_script)
            print(f"Executed schema from {schema_file}")
    
    # Read CSV using pandas
    df = pd.read_csv(csv_file)
    
    # Load into SQLite, appending to the table created by the schema script
    # We use if_exists='append' to respect our predefined schema.
    df.to_sql('azure_billing_data', conn, if_exists='append', index=False)
    
    print(f"Successfully loaded {len(df)} rows into 'azure_billing_data' table.")
    
    # Verify data
    cursor.execute("SELECT count(*) FROM azure_billing_data")
    count = cursor.fetchone()[0]
    print(f"Total rows in database: {count}")
    
    conn.close()

if __name__ == "__main__":
    load_data_to_sqlite()
