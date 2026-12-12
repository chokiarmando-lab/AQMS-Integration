
from app.integrations.ai2 import AI2Client
import json

client = AI2Client()

sensor_data = {
    "suhu": 30.5,
    "kelembaban": 65,
    "pm10": 40,
    "pm25": 20,
    "barometer": 705
}

try:
    print("Mengirim data sensor ke AI 2...")

    result = client.detect_anomaly(sensor_data)

    print("\nAI 2 DETECTION SUCCESS")
    print("\nSensor Data:")
    print(json.dumps(sensor_data, indent=4))

    print("\nDetection Result:")
    print(json.dumps(result, indent=4))

except Exception as error:
    print("\nAI 2 DETECTION FAILED")
    print(error)
