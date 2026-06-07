import pandas as pd
import sqlite3


def load_csv_to_db(csv_path, db_name, table_name):

    df = pd.read_csv(csv_path)
    conn = sqlite3.connect(db_name)
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    print(f"Success! Data loaded into {db_name} table: {table_name}")
    conn.close()

if __name__ == "__main__":
    load_csv_to_db('../data/train.csv', '../store_sales.db', 'sales_data')