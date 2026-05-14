import os
import pandas as pd

# Locate dataset path automatically
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
file_path = os.path.join(BASE_DIR, "data", "dengue_temporal.csv")

# Load dataset
df = pd.read_csv(file_path, low_memory=False)

# Keep only useful columns
df = df[["adm_0_name", "Year", "dengue_total"]]

# Rename columns
df.columns = ["country", "year", "cases"]

# Remove missing values
df = df.dropna()

# Sort dataset
df = df.sort_values(["country", "year"])

# Detect spikes using rolling average
df["rolling_mean"] = df.groupby("country")["cases"].transform(
    lambda x: x.rolling(window=3).mean()
)

df["spike_detected"] = df["cases"] > (df["rolling_mean"] * 1.5)

# Extract spike rows
spikes = df[df["spike_detected"] == True]

print("\n⚠ Outbreak spikes detected:\n")
print(spikes.head())

# Save results
output_path = os.path.join(BASE_DIR, "data", "outbreak_spikes.csv")
spikes.to_csv(output_path, index=False)

print("\n✅ Spike detection completed!")