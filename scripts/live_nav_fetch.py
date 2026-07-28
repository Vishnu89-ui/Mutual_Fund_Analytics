import requests
import pandas as pd
import os

# Folder to save files
save_folder = "../data/raw"

# AMFI Scheme Codes
schemes = {
    "HDFC_Top100": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

for name, code in schemes.items():

    print("=" * 60)
    print(f"Fetching {name} ({code})")

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        df = pd.DataFrame(data["data"])

        file_name = os.path.join(save_folder, f"{name}.csv")

        df.to_csv(file_name, index=False)

        print("Saved:", file_name)
        print("Rows:", len(df))

    else:

        print("Failed:", code)

print("\nAll NAV files downloaded successfully.")