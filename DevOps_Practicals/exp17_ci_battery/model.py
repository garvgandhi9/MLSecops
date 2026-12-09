# Thermal Battery Monitoring - model training and evaluation
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

FEATURES = ["voltage", "temperature", "capacity"]


def load_data(path="battery_data.csv"):
    df = pd.read_csv(path)
    return df[FEATURES], df["status"]


def train_and_evaluate():
    X, y = load_data()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

    model = DecisionTreeClassifier(max_depth=3, random_state=42)
    model.fit(X_train, y_train)

    accuracy = accuracy_score(y_test, model.predict(X_test))
    return model, accuracy


if __name__ == "__main__":
    model, acc = train_and_evaluate()
    print("Model accuracy:", round(acc * 100, 2), "%")
