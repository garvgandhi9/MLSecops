# Model evaluation tests for Thermal Battery Monitoring (run with: pytest -v)
import pandas as pd
from model import load_data, train_and_evaluate, FEATURES


def test_data_has_no_missing_values():
    X, y = load_data()
    assert X.isnull().sum().sum() == 0


def test_model_accuracy_above_80():
    model, accuracy = train_and_evaluate()
    print("Accuracy:", accuracy)
    assert accuracy >= 0.80


def test_predictions_are_valid_labels():
    model, _ = train_and_evaluate()
    X, _ = load_data()
    preds = model.predict(X.head(20))
    assert set(preds) <= {"Healthy", "Faulty"}


def test_overheated_battery_is_faulty():
    model, _ = train_and_evaluate()
    hot = pd.DataFrame([[3.7, 70.0, 2.0]], columns=FEATURES)
    assert model.predict(hot)[0] == "Faulty"
