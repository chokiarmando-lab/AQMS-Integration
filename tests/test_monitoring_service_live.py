
from app.services.monitoring_service import MonitoringService
import json

service = MonitoringService()

sensor_data = {
    "suhu": 30.5,
    "kelembaban": 65,
    "pm10": 40,
    "pm25": 20,
    "barometer": 705
}

try:
    print("Mengirim data melalui MonitoringService...")

    result = service.analyze_sensor_data(sensor_data)

    print("\nMONITORING SERVICE SUCCESS")
    print(json.dumps(result, indent=4))

except Exception as error:
    print("\nMONITORING SERVICE FAILED")
    print(error)
