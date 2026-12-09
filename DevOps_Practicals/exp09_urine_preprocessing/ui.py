# Simple UI for Urine test dataset preparation
import tkinter as tk
import pandas as pd
from sklearn.preprocessing import LabelEncoder

FILE = "urine_test_data.csv"


def show(text):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)


def show_data():
    df = pd.read_csv(FILE)
    show(df.to_string() + "\n\nMissing values:\n" + df.isnull().sum().to_string())


def fill_missing():
    df = pd.read_csv(FILE)
    num_cols = df.select_dtypes(include="number").columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].fillna(df[col].mode()[0])
    return df


def fill_data():
    show("Missing values filled (numbers -> median, text -> most frequent)\n\n" + fill_missing().to_string())


def encode_data():
    df = fill_missing().drop(columns=["patient_id"])
    text = "Label encoding:\n"
    for col in df.select_dtypes(include="object").columns:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        text += f"  {col}: {dict(zip(le.classes_, map(int, le.transform(le.classes_))))}\n"
    df.to_csv("urine_ready.csv", index=False)
    show(text + "\nEncoded dataset (ready for classification):\n" + df.to_string()
         + "\n\nSaved to urine_ready.csv")


root = tk.Tk()
root.title("Urine Test - Data Preparation")
root.geometry("780x450")

tk.Label(root, text="Urine Test - Health Status Data Preparation", font=("Arial", 14, "bold")).pack(pady=8)

buttons = tk.Frame(root)
buttons.pack()
tk.Button(buttons, text="1. Show Data", command=show_data, width=18).grid(row=0, column=0, padx=5)
tk.Button(buttons, text="2. Fill Missing Values", command=fill_data, width=20).grid(row=0, column=1, padx=5)
tk.Button(buttons, text="3. Encode Categories", command=encode_data, width=20, bg="lightyellow").grid(row=0, column=2, padx=5)

output = tk.Text(root, height=20, width=92, font=("Courier", 10))
output.pack(pady=10)

root.mainloop()
