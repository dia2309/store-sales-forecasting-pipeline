# Store Sales Forecasting Pipeline 

An automated, end-to-end Machine Learning pipeline that ingests raw retail data, engineers temporal and statistical features, flags anomalies, and accurately predicts future store sales.

## Tech Stack
* **Language:** Python
* **Data Processing:** Pandas, NumPy
* **Machine Learning:** Scikit-Learn (Random Forest Regressor)
* **Database:** SQLite

## Quick Start
1. **Install Dependencies:**
   `pip install -r requirements.txt`

2. **Run the ETL Pipeline** (Builds the database and engineers features):
   `python src/main.py`

3. **Train the Model** (Evaluates predictions):
   `python src/modeling.py`

## Key Results
* Resolved categorical data leakage using One-Hot Encoding and grouped statistical baselines.
* Achieved a highly accurate **R² Score of 0.94** using a Random Forest Regressor.
* Implemented Z-score analysis (Threshold > 3) to automatically filter extreme data anomalies.
