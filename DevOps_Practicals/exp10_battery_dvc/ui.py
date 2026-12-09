# Simple UI for Thermal Battery data cleaning (dataset versions for DVC)
import tkinter as tk
import pandas as pd

FILE = "battery_data.csv"


def show(text):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)


def show_data():
    df = pd.read_csv(FILE)
    show(df.to_string() + f"\n\nDuplicates: {df.duplicated().sum()}\nMissing values:\n"
         + df.isnull().sum().to_string())


def clean_and_save():
    df = pd.read_csv(FILE).drop_duplicates()
    num_cols = df.select_dtypes(include="number").columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())

    version = "Version 1"
    if v2.get():
        df = df[df["temperature"] <= 60]
        version = "Version 2 (readings above 60 C removed)"

    df = df[["cycle", "voltage", "temperature", "capacity", "status"]]
    df.to_csv("battery_clean.csv", index=False)
    show(f"{version}\nSaved battery_clean.csv with {len(df)} rows\n\n" + df.to_string()
         + "\n\nNow version it in the terminal:  python -m dvc add battery_clean.csv")


def show_current():
    try:
        df = pd.read_csv("battery_clean.csv")
        show(f"Current battery_clean.csv has {len(df)} rows\n\n" + df.to_string())
    except FileNotFoundError:
        show("battery_clean.csv not created yet - click Clean + Save first")


root = tk.Tk()
root.title("Thermal Battery - Data Versioning")
root.geometry("700x430")

tk.Label(root, text="Thermal Battery - Cleaning + DVC Versions", font=("Arial", 14, "bold")).pack(pady=8)

buttons = tk.Frame(root)
buttons.pack()
tk.Button(buttons, text="1. Show Raw Data", command=show_data, width=16).grid(row=0, column=0, padx=5)
v2 = tk.BooleanVar()
tk.Checkbutton(buttons, text="Version 2", variable=v2).grid(row=0, column=1, padx=5)
tk.Button(buttons, text="2. Clean + Save", command=clean_and_save, width=16, bg="khaki").grid(row=0, column=2, padx=5)
tk.Button(buttons, text="3. Show Current Version", command=show_current, width=20).grid(row=0, column=3, padx=5)

output = tk.Text(root, height=19, width=82, font=("Courier", 10))
output.pack(pady=10)

root.mainloop()
