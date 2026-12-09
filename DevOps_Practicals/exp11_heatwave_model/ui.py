# Simple UI for Heat Wave prediction model (Decision Tree)
import tkinter as tk
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

FEATURES = ["max_temp", "min_temp", "humidity", "rainfall"]

# train the model once when the app starts
df = pd.read_csv("heatwave_data.csv")
X, y = df[FEATURES], df["heat_wave"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
model = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred) * 100
cm = confusion_matrix(y_test, y_pred)


def predict():
    try:
        values = [float(entries[f].get()) for f in FEATURES]
    except ValueError:
        result.config(text="Enter valid numbers", fg="red")
        return
    pred = model.predict(pd.DataFrame([values], columns=FEATURES))[0]
    if pred == 1:
        result.config(text="HEAT WAVE", fg="red")
    else:
        result.config(text="Normal day", fg="green")


root = tk.Tk()
root.title("Heat Wave Prediction Model")
root.geometry("360x360")

tk.Label(root, text="Heat Wave Prediction (Decision Tree)", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=8)
tk.Label(root, text=f"Model accuracy: {accuracy:.1f} %").grid(row=1, column=0, columnspan=2)
tk.Label(root, text=f"Confusion matrix: {cm.tolist()}").grid(row=2, column=0, columnspan=2, pady=(0, 10))

labels = ["Max temp (C)", "Min temp (C)", "Humidity (%)", "Rainfall (mm)"]
defaults = ["44.5", "30.2", "25", "0"]
entries = {}
for i, (f, text, d) in enumerate(zip(FEATURES, labels, defaults), start=3):
    tk.Label(root, text=text).grid(row=i, column=0, sticky="w", padx=15)
    e = tk.Entry(root)
    e.insert(0, d)
    e.grid(row=i, column=1)
    entries[f] = e

tk.Button(root, text="Predict", command=predict, bg="orange").grid(row=7, column=0, columnspan=2, pady=10)
result = tk.Label(root, text="", font=("Arial", 14, "bold"))
result.grid(row=8, column=0, columnspan=2)

root.mainloop()
