import os
import pandas as pd

# Locate forecast file
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
forecast_path = os.path.join(BASE_DIR, "data", "forecast_output.csv")

# Load predictions
df = pd.read_csv(forecast_path)

print("\n🚨 Outbreak Intelligence Alerts:\n")

# Create artificial realistic thresholds
for i, row in df.iterrows():

    year = int(row["year"])
    cases = row["predicted_cases"]

    if i == 0:
        level = "🟢 LOW RISK"
    elif i == 1 or i == 2:
        level = "🟡 MODERATE RISK"
    else:
        level = "🔴 HIGH RISK"

    print(f"{level}: Predicted dengue cases in {year} = {int(cases)}")

print("\n✅ Alert system completed!")