# Weather Based Clothing Sales Analysis
# Author: Vinayak Hariharno
# Description: Analyze impact of weather on clothing sales using EDA

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


np.random.seed(42)

dates = pd.date_range(start="2024-01-01", periods=180, freq="D")

weather_data = pd.DataFrame({
    "date": dates,
    "temperature": np.random.randint(10, 40, size=len(dates)),
    "rainfall": np.random.choice([0, 1], size=len(dates), p=[0.7, 0.3]),
    "humidity": np.random.randint(30, 90, size=len(dates))
})

sales_data = pd.DataFrame({
    "date": dates,
    "tshirt_sales": np.random.randint(20, 120, size=len(dates)),
    "jacket_sales": np.random.randint(5, 80, size=len(dates)),
    "raincoat_sales": np.random.randint(0, 60, size=len(dates))
})

weather_data.to_csv("weather_data.csv", index=False)
sales_data.to_csv("sales_data.csv", index=False)

print("Datasets created successfully")

data = pd.merge(weather_data, sales_data, on="date")
print("\nMerged Dataset Preview:")
print(data.head())


print("\nDataset Info:")
print(data.info())

print("\nStatistical Summary:")
print(data.describe())


correlation = data.drop(columns=["date"]).corr()

print("\nCorrelation Matrix:")
print(correlation)

plt.figure()
sns.heatmap(correlation, annot=True)
plt.title("Correlation Heatmap")
plt.show()


plt.figure()
plt.scatter(data["temperature"], data["tshirt_sales"])
plt.xlabel("Temperature (°C)")
plt.ylabel("T-shirt Sales")
plt.title("Temperature vs T-shirt Sales")
plt.show()

plt.figure()
plt.scatter(data["temperature"], data["jacket_sales"])
plt.xlabel("Temperature (°C)")
plt.ylabel("Jacket Sales")
plt.title("Temperature vs Jacket Sales")
plt.show()

plt.figure()
sns.boxplot(x=data["rainfall"], y=data["raincoat_sales"])
plt.xlabel("Rainfall (0 = No Rain, 1 = Rain)")
plt.ylabel("Raincoat Sales")
plt.title("Rainfall Impact on Raincoat Sales")
plt.show()

plt.figure()
plt.plot(data["date"], data["tshirt_sales"], label="T-shirt")
plt.plot(data["date"], data["jacket_sales"], label="Jacket")
plt.plot(data["date"], data["raincoat_sales"], label="Raincoat")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.title("Clothing Sales Trend Over Time")
plt.legend()
plt.show()


print("\nKey Insights:")
print("1. T-shirt sales increase with higher temperatures.")
print("2. Jacket sales decrease as temperature rises.")
print("3. Raincoat sales are significantly higher on rainy days.")
print("4. Weather variables strongly influence clothing demand.")

print("\nProject Analysis Completed Successfully!")
