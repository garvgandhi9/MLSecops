# Simple UI for Thermal Battery health model (uses model.py)
import tkinter as tk
import pandas as pd
from model import train_and_evaluate, FEATURES

model, accuracy = train_and_evaluate()


def predict():
    try:
        values = [float(entries[f].get()) for f in FEATURES]
    except ValueError:
        result.config(text="Enter valid numbers", fg="red")
        return
    pred = model.predict(pd.DataFrame([values], columns=FEATURES))[0]
    result.config(text=f"Battery status: {pred}", fg="red" if pred == "Faulty" else "green")


root = tk.Tk()
root.title("Thermal Battery Health")
root.geometry("340x270")

tk.Label(root, text="Thermal Battery Health Model", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=8)
tk.Label(root, text=f"Model accuracy: {accuracy * 100:.1f} %").grid(row=1, column=0, columnspan=2, pady=(0, 10))

labels = ["Voltage (V)", "Temperature (C)", "Capacity (Ah)"]
defaults = ["3.7", "70", "2.0"]
entries = {}
for i, (f, text, d) in enumerate(zip(FEATURES, labels, defaults), start=2):
    tk.Label(root, text=text).grid(row=i, column=0, sticky="w", padx=15)
    e = tk.Entry(root)
    e.insert(0, d)
    e.grid(row=i, column=1)
    entries[f] = e

tk.Button(root, text="Check Battery", command=predict, bg="khaki").grid(row=5, column=0, columnspan=2, pady=10)
result = tk.Label(root, text="", font=("Arial", 13, "bold"))
result.grid(row=6, column=0, columnspan=2)

root.mainloop()
