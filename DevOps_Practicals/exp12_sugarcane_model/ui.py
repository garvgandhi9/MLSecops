# Simple UI for Sugarcane Irrigation prediction model (Decision Tree)
import tkinter as tk
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

FEATURES = ["soil_moisture", "temperature", "humidity", "rainfall"]

# train the model once when the app starts
df = pd.read_csv("irrigation_data.csv")
X, y = df[FEATURES], df["irrigation"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1, stratify=y)
model = DecisionTreeClassifier(max_depth=4, random_state=1).fit(X_train, y_train)
accuracy = accuracy_score(y_test, model.predict(X_test)) * 100


def predict():
    try:
        values = [float(entries[f].get()) for f in FEATURES]
    except ValueError:
        result.config(text="Enter valid numbers", fg="red")
        return
    pred = model.predict(pd.DataFrame([values], columns=FEATURES))[0]
    result.config(text=f"Irrigation needed: {pred}", fg="blue" if pred == "Yes" else "green")


root = tk.Tk()
root.title("Sugarcane Irrigation Prediction Model")
root.geometry("380x330")

tk.Label(root, text="Sugarcane Irrigation (Decision Tree)", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=8)
tk.Label(root, text=f"Model accuracy: {accuracy:.1f} %").grid(row=1, column=0, columnspan=2, pady=(0, 10))

labels = ["Soil moisture (%)", "Temperature (C)", "Humidity (%)", "Rainfall (mm)"]
defaults = ["30.5", "34", "45", "0"]
entries = {}
for i, (f, text, d) in enumerate(zip(FEATURES, labels, defaults), start=2):
    tk.Label(root, text=text).grid(row=i, column=0, sticky="w", padx=15)
    e = tk.Entry(root)
    e.insert(0, d)
    e.grid(row=i, column=1)
    entries[f] = e

tk.Button(root, text="Predict", command=predict, bg="lightgreen").grid(row=6, column=0, columnspan=2, pady=10)
result = tk.Label(root, text="", font=("Arial", 13, "bold"))
result.grid(row=7, column=0, columnspan=2)

root.mainloop()
