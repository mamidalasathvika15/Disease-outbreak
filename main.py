import pandas as pd

# Load dataset
data = pd.read_csv("disease_data.csv")

# Show first few rows
print("Dataset Preview:")
print(data.head())

# Basic statistics
print("\nDataset Summary:")
print(data.describe())

# Simple trend detection
average_cases = data["cases"].mean()

print("\nAverage number of cases:", average_cases)

# Detect possible abnormal increase
high_cases = data[data["cases"] > average_cases]

print("\nRegions with above-average cases:")
print(high_cases)