import pandas as pd
import matplotlib.pyplot as plt

forecast_data = pd.read_csv(
    "data/forecast_output.csv",
    low_memory=False
)

print(forecast_data.columns)  # run once to confirm column names


# Example expected columns:
# Year, Predicted_Cases

plt.figure(figsize=(10,5))

plt.plot(
    forecast_data.iloc[:,0],
    forecast_data.iloc[:,1],
    marker='o'
)

plt.title("Forecasted Outbreak Trend")
plt.xlabel("Year")
plt.ylabel("Predicted Dengue Cases")

plt.grid(True)

plt.savefig("forecast_graph.png")
plt.show()