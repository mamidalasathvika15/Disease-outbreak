import os
import pandas as pd

# Automatically locate project root
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# Build correct dataset path
file_path = os.path.join(BASE_DIR, "data", "dengue_temporal.csv")

# Load dataset
df = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print(df.head())