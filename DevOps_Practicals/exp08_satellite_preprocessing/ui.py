# Simple UI for Satellite telemetry data preparation
import tkinter as tk
import numpy as np
import pandas as pd
from sklearn.feature_selection import VarianceThreshold
from sklearn.preprocessing import StandardScaler

FILE = "satellite_telemetry.csv"


def show(text):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)


def show_data():
    df = pd.read_csv(FILE)
    show(df.to_string() + f"\n\nDuplicates: {df.duplicated().sum()}   -999 codes: {(df == -999).sum().sum()}")


def clean():
    df = pd.read_csv(FILE).drop_duplicates().replace(-999, np.nan)
    num_cols = df.select_dtypes(include="number").columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())
    return df


def clean_data():
    show("Duplicates removed, -999 replaced, missing values filled with median\n\n" + clean().to_string())


def select_and_normalize():
    features = clean().drop(columns=["timestamp", "satellite_id"])
    selector = VarianceThreshold(threshold=0.0).fit(features)
    kept = features.columns[selector.get_support()]
    removed = [c for c in features.columns if c not in kept]

    scaled = pd.DataFrame(StandardScaler().fit_transform(features[kept]), columns=kept).round(3)
    scaled.to_csv("telemetry_ready.csv", index=False)
    show(f"Removed constant features: {removed}\nSelected features: {list(kept)}\n\n"
         "Normalized data (mean 0, std 1):\n" + scaled.to_string()
         + "\n\nSaved to telemetry_ready.csv")


root = tk.Tk()
root.title("Satellite Telemetry - Data Preparation")
root.geometry("740x430")

tk.Label(root, text="Satellite Telemetry - Data Preparation", font=("Arial", 14, "bold")).pack(pady=8)

buttons = tk.Frame(root)
buttons.pack()
tk.Button(buttons, text="1. Show Data", command=show_data, width=18).grid(row=0, column=0, padx=5)
tk.Button(buttons, text="2. Clean Data", command=clean_data, width=18).grid(row=0, column=1, padx=5)
tk.Button(buttons, text="3. Select + Normalize", command=select_and_normalize, width=20, bg="lightblue").grid(row=0, column=2, padx=5)

output = tk.Text(root, height=19, width=88, font=("Courier", 10))
output.pack(pady=10)

root.mainloop()
