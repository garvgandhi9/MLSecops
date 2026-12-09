# Sugarcane Irrigation Prediction - Decision Tree Classifier
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

df = pd.read_csv("irrigation_data.csv")
print("Dataset shape:", df.shape)
print(df.head())

# soil moisture + weather parameters
X = df[["soil_moisture", "temperature", "humidity", "rainfall"]]
y = df["irrigation"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1, stratify=y)

model = DecisionTreeClassifier(max_depth=4, random_state=1)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

# show prediction results
results = X_test.copy()
results["Actual"] = y_test.values
results["Predicted"] = y_pred
print("\nPrediction results on test data:")
print(results.to_string())

print("\nAccuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")

# predict for a new field reading
new_field = pd.DataFrame([[30.5, 34.0, 45, 0.0]], columns=X.columns)
print("\nNew field (moisture 30.5%, temp 34 C, no rain) -> Irrigation needed:",
      model.predict(new_field)[0])
