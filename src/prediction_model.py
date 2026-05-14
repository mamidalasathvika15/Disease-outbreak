import os
import pandas as pd
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# Locate dataset
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
file_path = os.path.join(BASE_DIR, "data", "dengue_temporal.csv")

# Load dataset
df = pd.read_csv(file_path, low_memory=False)

# Select useful columns
df = df[["adm_0_name", "Year", "dengue_total"]]
df.columns = ["country", "year", "cases"]

# Remove missing values
df = df.dropna()

# Select one country for demo prediction
country_name = df["country"].unique()[0]
country_df = df[df["country"] == country_name]

# Prepare training data
X = country_df[["year"]]
y = country_df["cases"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

# Train model
model = XGBRegressor(n_estimators=100)
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, predictions)

print(f"\n📊 Forecasting country: {country_name}")
print(f"Mean Absolute Error: {mae:.2f}")

# Predict next 5 years
future_years = pd.DataFrame({
    "year": range(country_df["year"].max()+1,
                  country_df["year"].max()+6)
})

future_predictions = model.predict(future_years)

future_years["predicted_cases"] = future_predictions

print("\n📈 Future outbreak predictions:\n")
print(future_years)

# Save output
output_path = os.path.join(BASE_DIR, "data", "forecast_output.csv")
future_years.to_csv(output_path, index=False)

print("\n✅ Forecasting completed!")