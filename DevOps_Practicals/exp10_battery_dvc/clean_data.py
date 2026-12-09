# Thermal Battery Monitoring - Data Cleaning and Feature Selection
import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Set this to True to make dataset VERSION 2 (removes overheated readings)
REMOVE_OVERHEATED = False

df = pd.read_csv("battery_data.csv")
print("Original shape:", df.shape)

# 1. Cleaning
df = df.drop_duplicates()
num_cols = df.select_dtypes(include="number").columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())
print("After removing duplicates and filling missing values:", df.shape)

if REMOVE_OVERHEATED:
    df = df[df["temperature"] <= 60]
    print("Version 2: removed readings above 60 C ->", df.shape)

# 2. Feature selection - operator name and battery id do not affect battery health
selected = ["cycle", "voltage", "temperature", "capacity", "status"]
df = df[selected]

df.to_csv("battery_clean.csv", index=False)
print("Saved battery_clean.csv with", len(df), "rows and columns:", list(df.columns))
