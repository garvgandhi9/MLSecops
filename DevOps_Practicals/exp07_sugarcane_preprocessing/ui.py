# Simple UI for Sugarcane soil moisture data preprocessing
import tkinter as tk
import pandas as pd

FILE = "soil_moisture_data.csv"


def show(text):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)


def show_data():
    df = pd.read_csv(FILE)
    show(df.to_string() + f"\n\nRows: {len(df)}   Duplicates: {df.duplicated().sum()}"
         + "\n\nMissing values:\n" + df.isnull().sum().to_string())


def clean():
    df = pd.read_csv(FILE)
    before = len(df)
    df = df.drop_duplicates()
    num_cols = df.select_dtypes(include="number").columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())
    df["crop_stage"] = df["crop_stage"].fillna(df["crop_stage"].mode()[0])
    return df, before


def clean_data():
    df, before = clean()
    show(f"Removed {before - len(df)} duplicate rows, filled missing values\n\n" + df.to_string())


def select_features():
    df, _ = clean()
    df = df.drop(columns=["field_id", "date"])
    df["target"] = df["irrigation_needed"].map({"Yes": 1, "No": 0})
    corr = df.select_dtypes(include="number").corr()["target"].drop("target")

    selected = ["soil_moisture", "air_temp", "humidity", "rainfall"]
    final_df = df[selected + ["irrigation_needed"]]
    final_df.to_csv("soil_clean.csv", index=False)
    show("Correlation with irrigation_needed:\n" + corr.round(3).to_string()
         + f"\n\nSelected features: {selected}\n\n" + final_df.to_string()
         + "\n\nSaved to soil_clean.csv")


root = tk.Tk()
root.title("Sugarcane Irrigation - Data Preprocessing")
root.geometry("760x440")

tk.Label(root, text="Sugarcane Irrigation - Data Preprocessing", font=("Arial", 14, "bold")).pack(pady=8)

buttons = tk.Frame(root)
buttons.pack()
tk.Button(buttons, text="1. Show Data", command=show_data, width=18).grid(row=0, column=0, padx=5)
tk.Button(buttons, text="2. Remove Duplicates + Fill", command=clean_data, width=22).grid(row=0, column=1, padx=5)
tk.Button(buttons, text="3. Select Features", command=select_features, width=18, bg="lightgreen").grid(row=0, column=2, padx=5)

output = tk.Text(root, height=19, width=90, font=("Courier", 10))
output.pack(pady=10)

root.mainloop()
