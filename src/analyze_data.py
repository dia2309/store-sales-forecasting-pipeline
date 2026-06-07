import pandas as pd
import sqlite3
import seaborn as sns
import matplotlib.pyplot as plt

def engineer_features(df):
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'])
        df['day_of_week'] = df['date'].dt.dayofweek
        df['is_weekend'] = df['day_of_week'].apply(lambda x: 1 if x >= 5 else 0)

    df['rolling_avg_sales'] = df.groupby(['store_nbr', 'family'])['sales'].transform(
        lambda x: x.rolling(window=7, min_periods=1).mean()
    )
    return df


def run_statistical_analysis():
    conn = sqlite3.connect('../store_sales.db')

    query = "SELECT * FROM sales_data LIMIT 1000"
    df = pd.read_sql_query(query, conn)

    df = engineer_features(df)

    print("--- Statistical Summary ---")
    print(df.describe())

    df['sales_zscore'] = (df['sales'] - df['sales'].mean()) / df['sales'].std()
    anomalies = df[df['sales_zscore'].abs() > 3]

    print("\n--- Detected Statistical Anomalies (Z-score > 3) ---")
    print(anomalies[['id', 'sales', 'sales_zscore']])

    sns.set_theme(style="darkgrid")
    cols_to_plot = ['sales', 'rolling_avg_sales']
    df[cols_to_plot].plot(kind='line', figsize=(10, 6))
    plt.title("Sales vs. Rolling Average")
    plt.show()

    conn.close()

if __name__ == "__main__":
    run_statistical_analysis()