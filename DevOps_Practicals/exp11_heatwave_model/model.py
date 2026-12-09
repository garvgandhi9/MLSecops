# Heat Wave Monitoring - Decision Tree Model
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

df = pd.read_csv("heatwave_data.csv")
print("Dataset shape:", df.shape)
print(df.head())
print("\nHeat wave days (1) vs normal days (0):")
print(df["heat_wave"].value_counts())

X = df[["max_temp", "min_temp", "humidity", "rainfall"]]
y = df["heat_wave"]

# 30% data for testing, stratify keeps both classes in the test set
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

# train the model
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# evaluate
y_pred = model.predict(X_test)

print("\nAccuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Normal", "Heat Wave"]))

print("Feature importance:")
for name, score in zip(X.columns, model.feature_importances_):
    print(f"  {name:<11} {score:.3f}")

# predict for a new day
new_day = pd.DataFrame([[44.5, 30.2, 25, 0.0]], columns=X.columns)
result = model.predict(new_day)[0]
print("\nNew day (max 44.5 C) ->", "HEAT WAVE" if result == 1 else "Normal")
