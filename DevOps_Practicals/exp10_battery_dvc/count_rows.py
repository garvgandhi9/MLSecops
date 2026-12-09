# Prints how many rows are in the current version of the dataset
import pandas as pd

df = pd.read_csv("battery_clean.csv")
print("battery_clean.csv has", len(df), "rows")
print("Max temperature in data:", df["temperature"].max())
