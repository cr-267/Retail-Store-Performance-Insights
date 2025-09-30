"""azure/ml_model_training.py
Train a RandomForestRegressor on cleaned_sales.csv, save model and metrics.
"""
import os, joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'cleaned_sales.csv')
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'azure', 'rf_model.joblib')

def prepare_features(df):
    # Use common numeric columns if present, otherwise construct sensible defaults
    possible_features = ['Quantity', 'Price_per_Unit', 'Month', 'Year']
    features = [c for c in possible_features if c in df.columns]
    X = df[features]
    y = df['Total_Amount']
    return X, y

def train():
    df = pd.read_csv(DATA_PATH)
    X, y = prepare_features(df)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    mae = mean_absolute_error(y_test, preds)
    r2 = r2_score(y_test, preds)
    print(f"MAE: {mae:.4f}")
    print(f"R2: {r2:.4f}")
    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")
    # Save metrics
    with open(os.path.join(os.path.dirname(__file__), '..', 'azure', 'metrics.txt'), 'w') as f:
        f.write(f"MAE: {mae}\nR2: {r2}\n")

if __name__ == '__main__':
    train()
