import sqlite3
import pandas as pd
import os
from src.load_data import load_csv_to_db
from src.analyze_data import engineer_features


def run_pipeline():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    db_path = os.path.join(base_dir, 'store_sales.db')
    csv_path = os.path.join(base_dir, 'data', 'train.csv')

    print(f"Looking for data at: {csv_path}")

    load_csv_to_db(csv_path, db_path, 'raw_sales')

    conn = sqlite3.connect(db_path)
    df = pd.read_sql("SELECT * FROM raw_sales", conn)

    print("Transforming data...")
    df = engineer_features(df)
    df['is_anomaly'] = (df['sales'] - df['sales'].mean()).abs() > (3 * df['sales'].std())

    print("Loading to database...")
    df.to_sql('processed_sales', conn, if_exists='replace', index=False)
    conn.close()
    print("Pipeline complete. Processed data saved to 'processed_sales' table.")

if __name__ == "__main__":
    run_pipeline()