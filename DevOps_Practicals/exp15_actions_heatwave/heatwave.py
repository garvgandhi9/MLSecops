# Heat Wave Monitoring - runs automatically on GitHub Actions
from datetime import datetime

temperatures = [38.5, 41.2, 43.0, 39.8, 44.6, 40.1, 36.9]
LIMIT = 40

print("Heat Wave Monitoring run at:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

alerts = [t for t in temperatures if t >= LIMIT]
print("Temperatures this week:", temperatures)
print("Average temperature:", round(sum(temperatures) / len(temperatures), 2))
print("Heat wave days:", len(alerts))

if len(alerts) >= 3:
    print("STATUS: Heat wave conditions this week")
else:
    print("STATUS: Normal week")
