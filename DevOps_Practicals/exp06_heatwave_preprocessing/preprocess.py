# Heat Wave Monitoring System - Data Preprocessing
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# 1. Load the weather dataset
df = pd.read_csv("weather_data.csv")
print("Shape of dataset:", df.shape)
print(df.head())

# 2. Identify missing values
print("\nMissing values in each column:")
print(df.isnull().sum())
print("Total missing values:", df.isnull().sum().sum())

# 3. Handle missing values
# numeric columns -> fill with mean, city -> fill with most common city
numeric_cols = df.select_dtypes(include="number").columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
df["city"] = df["city"].fillna(df["city"].mode()[0])

print("\nMissing values after handling:")
print(df.isnull().sum())

# 4. Normalize temperature related features to range 0 - 1
temp_cols = ["max_temp", "min_temp", "heat_index"]
print("\nBefore normalization:")
print(df[temp_cols].describe().loc[["min", "max"]])

scaler = MinMaxScaler()
df[temp_cols] = scaler.fit_transform(df[temp_cols])

print("\nAfter normalization:")
print(df[temp_cols].describe().loc[["min", "max"]])
print(df.head())

# 5. Save the clean dataset
df.to_csv("weather_clean.csv", index=False)
print("\nPreprocessed data saved to weather_clean.csv")
