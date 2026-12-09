# Sugarcane Irrigation Prediction System
# Decides whether a field needs water using soil moisture, temperature and rainfall

def needs_irrigation(soil_moisture, temperature, rainfall):
    if rainfall > 10:          # enough rain, no need to irrigate
        return "No"
    if soil_moisture < 35:     # soil is too dry for sugarcane
        return "Yes"
    if soil_moisture < 50 and temperature > 33:   # moderately dry + hot day
        return "Yes"
    return "No"


# field name, soil moisture (%), temperature (C), rainfall (mm)
fields = [
    ("Field A", 28, 31, 0),
    ("Field B", 55, 30, 2),
    ("Field C", 45, 36, 0),
    ("Field D", 30, 29, 18),
    ("Field E", 62, 34, 0),
]

print("===== Sugarcane Irrigation Prediction =====")
for name, moisture, temp, rain in fields:
    result = needs_irrigation(moisture, temp, rain)
    print(f"{name}: moisture={moisture}%, temp={temp}C, rain={rain}mm -> Irrigation needed: {result}")
