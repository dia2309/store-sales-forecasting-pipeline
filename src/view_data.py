import sqlite3
import pandas as pd
import os

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)


def view_processed_data():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_path = os.path.join(base_dir, 'store_sales.db')

    conn = sqlite3.connect(db_path)

    try:
        df = pd.read_sql("SELECT * FROM processed_sales LIMIT 10", conn)
        print("--- First 10 rows of processed_sales ---")
        print(df.head())
        print("\n--- Columns in the table ---")
        print(df.columns.tolist())
    except Exception as e:
        print(f"Error: Could not find table. {e}")
        print("Did you run main.py first?")

    conn.close()

if __name__ == "__main__":
    view_processed_data()