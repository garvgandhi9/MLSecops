# Heat Wave Prediction API with API key based access control
from flask import Flask, request, jsonify

app = Flask(__name__)

API_KEY = "heatwave-secret-123"   # only clients with this key are allowed


def predict_heatwave(max_temp, humidity):
    if max_temp >= 45:
        return "Severe Heat Wave"
    if max_temp >= 40 and humidity < 50:
        return "Heat Wave"
    return "Normal"


@app.route("/")
def home():
    return "Heat Wave Prediction API is running"


@app.route("/predict", methods=["POST"])
def predict():
    key = request.headers.get("x-api-key")

    if key is None:
        return jsonify({"error": "API key missing. Access denied."}), 401
    if key != API_KEY:
        return jsonify({"error": "Invalid API key. Access denied."}), 403

    data = request.get_json()
    result = predict_heatwave(data["max_temp"], data["humidity"])
    return jsonify({"max_temp": data["max_temp"], "humidity": data["humidity"],
                    "prediction": result}), 200


if __name__ == "__main__":
    app.run(port=5000, debug=True)
