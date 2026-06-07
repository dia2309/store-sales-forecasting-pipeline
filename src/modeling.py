import sqlite3
import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score


def train_model():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_path = os.path.join(base_dir, 'store_sales.db')

    conn = sqlite3.connect(db_path)
    df = pd.read_sql("SELECT * FROM processed_sales LIMIT 50000", conn)
    conn.close()

    df = df.dropna()
    print(f"Data loaded. Processing {len(df)} rows...")

    features = ['store_nbr', 'family', 'onpromotion', 'day_of_week', 'is_weekend', 'rolling_avg_sales']
    target = 'sales'

    X = df[features]
    y = df[target]

    X = pd.get_dummies(X, columns=['store_nbr', 'family'], drop_first=True)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("Training Random Forest model (this might take a moment)...")
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    mse = mean_squared_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)

    results_df = pd.DataFrame({
        'Actual_Sales': y_test.values,
        'Predicted_Sales': predictions.round(2)
    })

    results_df['Error'] = (results_df['Actual_Sales'] - results_df['Predicted_Sales']).round(2)

    print("\n--- Actual vs. Predicted Sales (Random Sample of 10 days) ---")
    print(results_df.sample(10, random_state=42))

    print("\n--- Model Performance ---")
    print(f"Mean Squared Error: {mse:.2f}")
    print(f"R^2 Score (Accuracy): {r2:.2f}")

    importances = model.feature_importances_
    feature_names = X.columns
    feature_importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': importances})

    print("\n--- Top 10 Feature Importances ---")
    print(feature_importance_df.sort_values(by='Importance', ascending=False).head(10))
    print("\nTraining Complete.")


if __name__ == "__main__":
    train_model()