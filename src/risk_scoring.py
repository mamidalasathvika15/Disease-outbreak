import os
import pandas as pd

# Locate dataset
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
file_path = os.path.join(BASE_DIR, "data", "dengue_temporal.csv")

# Load dataset
df = pd.read_csv(file_path, low_memory=False)

# Select required columns
df = df[["adm_0_name", "Year", "dengue_total"]]

# Rename columns
df.columns = ["country", "year", "cases"]

# Remove missing values
df = df.dropna()

# Compute country statistics
country_stats = df.groupby("country")["cases"].agg(["mean", "max"]).reset_index()

# Normalize risk score (0–100 scale)
country_stats["risk_score"] = (
    (country_stats["mean"] / country_stats["max"]) * 100
)

# Sort highest-risk countries first
country_stats = country_stats.sort_values("risk_score", ascending=False)

print("\n🌍 Country Risk Ranking:\n")
print(country_stats.head(10))

# Save results
output_path = os.path.join(BASE_DIR, "data", "country_risk_scores.csv")
country_stats.to_csv(output_path, index=False)

print("\n✅ Risk scoring completed!")