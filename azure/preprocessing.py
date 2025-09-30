"""azure/preprocessing.py
Data cleaning and feature engineering for the Retail Sales dataset.
Saves cleaned_sales.csv to ../data
"""
import pandas as pd
import os

def load_data(path):
    df = pd.read_csv(path)
    return df

def basic_cleaning(df):
    # Standardize column names
    df.columns = [c.strip().replace(' ', '_') for c in df.columns]
    # Try to infer Date column
    for col in ['Date', 'date', 'TransactionDate', 'transaction_date']:
        if col in df.columns:
            df['Date'] = pd.to_datetime(df[col], errors='coerce')
            break
    if 'Date' not in df.columns:
        # Attempt to parse first column as date
        try:
            df['Date'] = pd.to_datetime(df.iloc[:,0], errors='coerce')
        except Exception:
            pass
    # Create derived features
    df['Month'] = df['Date'].dt.month
    df['Year'] = df['Date'].dt.year
    # Fill missing numeric values with 0 (or better imputation as needed)
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    df[numeric_cols] = df[numeric_cols].fillna(0)
    # Drop rows without Date or Total_Amount
    if 'Total_Amount' in df.columns:
        df = df.dropna(subset=['Date','Total_Amount'])
    else:
        # If Total_Amount not present, try to compute from Quantity and Price_per_Unit
        if {'Quantity','Price_per_Unit'}.issubset(set(df.columns)):
            df['Total_Amount'] = df['Quantity'] * df['Price_per_Unit']
            df = df.dropna(subset=['Date','Total_Amount'])
    return df

if __name__ == '__main__':
    input_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'retail_sales_dataset.csv')
    output_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'cleaned_sales.csv')
    df = load_data(input_path)
    df_clean = basic_cleaning(df)
    df_clean.to_csv(output_path, index=False)
    print(f"Cleaned data written to {output_path}")