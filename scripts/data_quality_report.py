import pandas as pd
import os

data_path = "../data/raw"

csv_files = [f for f in os.listdir(data_path) if f.endswith(".csv")]

print("=" * 70)
print("DATA QUALITY REPORT")
print("=" * 70)

total_files = len(csv_files)

print(f"\nTotal CSV Files: {total_files}\n")

for file in csv_files:
    df = pd.read_csv(os.path.join(data_path, file))

    print(f"Dataset: {file}")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    missing = df.isnull().sum().sum()

    if missing == 0:
        print("Missing Values: None ✅")
    else:
        print(f"Missing Values: {missing}")

    print("-" * 70)

print("\nData Quality Check Completed Successfully.")