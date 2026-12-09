# Simple UI for the Heat Wave Prediction app
# (Docker runs app.py in the terminal; this window is the same app with a screen)
import tkinter as tk
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

FEATURES = ["max_temp", "min_temp", "humidity", "rainfall"]

df = pd.read_csv("heatwave_data.csv")
model = DecisionTreeClassifier(max_depth=3, random_state=42).fit(df[FEATURES], df["heat_wave"])


def predict():
    try:
        values = [float(entries[f].get()) for f in FEATURES]
    except ValueError:
        result.config(text="Enter valid numbers", fg="red")
        return
    pred = model.predict(pd.DataFrame([values], columns=FEATURES))[0]
    result.config(text="HEAT WAVE" if pred == 1 else "Normal day", fg="red" if pred == 1 else "green")


root = tk.Tk()
root.title("Heat Wave Prediction App")
root.geometry("340x300")

tk.Label(root, text="Heat Wave Prediction App", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

labels = ["Max temp (C)", "Min temp (C)", "Humidity (%)", "Rainfall (mm)"]
defaults = ["42.8", "30", "28", "0"]
entries = {}
for i, (f, text, d) in enumerate(zip(FEATURES, labels, defaults), start=1):
    tk.Label(root, text=text).grid(row=i, column=0, sticky="w", padx=15)
    e = tk.Entry(root)
    e.insert(0, d)
    e.grid(row=i, column=1)
    entries[f] = e

tk.Button(root, text="Predict", command=predict, bg="orange").grid(row=5, column=0, columnspan=2, pady=10)
result = tk.Label(root, text="", font=("Arial", 14, "bold"))
result.grid(row=6, column=0, columnspan=2)

root.mainloop()
