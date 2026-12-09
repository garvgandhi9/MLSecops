# Heat Wave Prediction App (runs inside Docker)
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

print("===== Heat Wave Prediction App (Docker) =====")

df = pd.read_csv("heatwave_data.csv")
X = df[["max_temp", "min_temp", "humidity", "rainfall"]]
y = df["heat_wave"]

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X, y)
print("Model trained on", len(df), "records")

# forecast for the next 5 days
forecast = pd.DataFrame({
    "max_temp":   [38.0, 41.5, 44.2, 39.1, 42.8],
    "min_temp":   [26.0, 29.0, 31.5, 27.0, 30.0],
    "humidity":   [55, 30, 22, 48, 28],
    "rainfall":   [2.0, 0.0, 0.0, 6.0, 0.0],
})

predictions = model.predict(forecast)
for day, (temp, pred) in enumerate(zip(forecast["max_temp"], predictions), start=1):
    print(f"Day {day}: max {temp} C -> {'HEAT WAVE' if pred == 1 else 'Normal'}")

print("Application finished successfully inside the container.")
