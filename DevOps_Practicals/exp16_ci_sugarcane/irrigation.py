# Sugarcane Irrigation Prediction application
import pandas as pd


def predict_irrigation(soil_moisture, temperature, rainfall):
    """Returns 'Yes' if the sugarcane field needs water, else 'No'."""
    if rainfall > 10:
        return "No"
    if soil_moisture < 35:
        return "Yes"
    if soil_moisture < 50 and temperature > 33:
        return "Yes"
    return "No"


def predict_file(path):
    df = pd.read_csv(path)
    df["irrigation"] = df.apply(
        lambda r: predict_irrigation(r["soil_moisture"], r["temperature"], r["rainfall"]), axis=1
    )
    return df


if __name__ == "__main__":
    result = predict_file("fields.csv")
    print(result)
