# Sends requests to the Heat Wave API with and without a valid key
import requests

URL = "http://127.0.0.1:5000/predict"
data = {"max_temp": 43.5, "humidity": 30}

tests = [
    ("1. No API key (unauthorized)", {}),
    ("2. Wrong API key (unauthorized)", {"x-api-key": "wrong-key"}),
    ("3. Correct API key (authorized)", {"x-api-key": "heatwave-secret-123"}),
]

for title, headers in tests:
    response = requests.post(URL, json=data, headers=headers)
    print(title)
    print("   Status code:", response.status_code)
    print("   Response   :", response.json())
    print()
