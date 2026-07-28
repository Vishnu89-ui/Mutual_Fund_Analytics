# Day 1 - Data Ingestion
import os
import pandas as pd

# Path to raw data folder
data_path = "../data/raw"

# Get all CSV files
csv_files = [f for f in os.listdir(data_path) if f.endswith(".csv")]

print("=" * 70)
print("MUTUAL FUND DATA INGESTION REPORT")
print("=" * 70)

for file in csv_files:
    print(f"\nProcessing: {file}")

    file_path = os.path.join(data_path, file)

    df = pd.read_csv(file_path)

    print("-" * 50)
    print("Shape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("=" * 70)

print("\nAll datasets loaded successfully.")