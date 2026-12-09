# Satellite Telemetry Data Preparation for Anomaly Detection
import numpy as np
import pandas as pd
from sklearn.feature_selection import VarianceThreshold
from sklearn.preprocessing import StandardScaler

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

df = pd.read_csv("satellite_telemetry.csv")
print("Original shape:", df.shape)
print(df.head())

# ---------- 1. Data cleaning ----------
print("\nDuplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# -999 is an error code from the sensor, treat it as missing
print("Rows with -999 error code:", (df == -999).sum().sum())
df = df.replace(-999, np.nan)

print("\nMissing values:")
print(df.isnull().sum())

numeric_cols = df.select_dtypes(include="number").columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
print("Missing values after cleaning:", df.isnull().sum().sum())

# ---------- 2. Feature selection ----------
# timestamp and satellite_id are identifiers, not sensor readings
features = df.drop(columns=["timestamp", "satellite_id"])

# remove columns that never change (variance = 0)
selector = VarianceThreshold(threshold=0.0)
selector.fit(features)
kept = features.columns[selector.get_support()]
removed = set(features.columns) - set(kept)
print("\nRemoved constant features:", removed)
print("Selected features:", list(kept))
features = features[kept]

# ---------- 3. Normalization ----------
scaler = StandardScaler()
scaled = pd.DataFrame(scaler.fit_transform(features), columns=kept)

print("\nAfter normalization (mean ~ 0, std ~ 1):")
print(scaled.describe().loc[["mean", "std"]].round(2))

scaled.to_csv("telemetry_ready.csv", index=False)
print("\nData ready for anomaly detection -> telemetry_ready.csv")
