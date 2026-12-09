# Tests for the irrigation prediction app (run with: pytest -v)
from irrigation import predict_irrigation, predict_file


def test_dry_soil_needs_water():
    assert predict_irrigation(25, 30, 0) == "Yes"


def test_wet_soil_no_water():
    assert predict_irrigation(65, 30, 0) == "No"


def test_heavy_rain_no_water():
    assert predict_irrigation(20, 35, 25) == "No"


def test_hot_and_medium_moisture():
    assert predict_irrigation(45, 36, 0) == "Yes"


def test_predict_file():
    df = predict_file("fields.csv")
    assert len(df) == 6
    assert set(df["irrigation"]) <= {"Yes", "No"}
