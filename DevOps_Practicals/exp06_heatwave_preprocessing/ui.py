# Simple UI for Heat Wave data preprocessing
import tkinter as tk
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

FILE = "weather_data.csv"


def show(text):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)


def show_data():
    df = pd.read_csv(FILE)
    show(df.to_string())


def missing_values():
    df = pd.read_csv(FILE)
    show("Missing values in each column:\n\n" + df.isnull().sum().to_string()
         + f"\n\nTotal missing: {df.isnull().sum().sum()}")


def clean_and_normalize():
    df = pd.read_csv(FILE)
    num_cols = df.select_dtypes(include="number").columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].mean())
    df["city"] = df["city"].fillna(df["city"].mode()[0])

    temp_cols = ["max_temp", "min_temp", "heat_index"]
    df[temp_cols] = MinMaxScaler().fit_transform(df[temp_cols]).round(3)
    df.to_csv("weather_clean.csv", index=False)

    show("Missing values filled (mean / most frequent city)\n"
         "Temperature columns normalized to 0 - 1\n\n"
         + df.to_string() + "\n\nSaved to weather_clean.csv")


root = tk.Tk()
root.title("Heat Wave - Data Preprocessing")
root.geometry("720x420")

tk.Label(root, text="Heat Wave Monitoring - Data Preprocessing", font=("Arial", 14, "bold")).pack(pady=8)

buttons = tk.Frame(root)
buttons.pack()
tk.Button(buttons, text="1. Show Data", command=show_data, width=18).grid(row=0, column=0, padx=5)
tk.Button(buttons, text="2. Missing Values", command=missing_values, width=18).grid(row=0, column=1, padx=5)
tk.Button(buttons, text="3. Clean + Normalize", command=clean_and_normalize, width=18, bg="orange").grid(row=0, column=2, padx=5)

output = tk.Text(root, height=18, width=85, font=("Courier", 10))
output.pack(pady=10)

root.mainloop()
