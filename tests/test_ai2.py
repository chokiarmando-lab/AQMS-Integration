
from app.integrations.ai2 import AI2Client

ai2 = AI2Client()

sensor_data = {
    "device_id": "AQM-01",
    "timestamp": "2026-12-10T10:00:00+07:00",
    "sensor_data": {
        "suhu": 30.5,
        "kelembaban": 65,
        "pm10": 120,
        "pm25": 55,
        "barometer": 705,
        "tvoc": 120
    }
}

print("=== TEST AI 2 ANOMALY DETECTION ===")

try:
    result = ai2.detect_anomaly(sensor_data)

    print("Anomaly Detection: SUCCESS")
    print("Detection Result:")
    print(result)

except Exception as error:
    print("Anomaly Detection: FAILED")
    print(error)


print("\n=== TEST AI 2 MODEL INFO ===")

try:
    result = ai2.get_model_info()

    print("Model Info: SUCCESS")
    print(result)

except Exception as error:
    print("Model Info: FAILED")
    print(error)
