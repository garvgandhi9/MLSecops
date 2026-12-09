# Sugarcane Irrigation Prediction - Soil Moisture Data Preprocessing
import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

df = pd.read_csv("soil_moisture_data.csv")
print("Original shape:", df.shape)
print(df.head())

# 1. Remove duplicate records
print("\nDuplicate rows found:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

# 2. Handle missing values
print("\nMissing values:")
print(df.isnull().sum())

numeric_cols = df.select_dtypes(include="number").columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
df["crop_stage"] = df["crop_stage"].fillna(df["crop_stage"].mode()[0])

print("\nMissing values after handling:", df.isnull().sum().sum())

# 3. Feature selection
# field_id and date do not affect irrigation, so drop them
df = df.drop(columns=["field_id", "date"])

# check how strongly each numeric feature is related to the target
df["target"] = df["irrigation_needed"].map({"Yes": 1, "No": 0})
corr = df.select_dtypes(include="number").corr()["target"].drop("target")
print("\nCorrelation with irrigation_needed:")
print(corr.sort_values(key=abs, ascending=False))

# keep features that are useful for irrigation
selected = ["soil_moisture", "air_temp", "humidity", "rainfall"]
final_df = df[selected + ["irrigation_needed"]]

print("\nSelected features:", selected)
print(final_df.head())
print("Final shape:", final_df.shape)

final_df.to_csv("soil_clean.csv", index=False)
print("\nClean data saved to soil_clean.csv")
