
from app.integrations.ai2 import AI2Client


class MonitoringService:
    def __init__(self):
        self.ai2 = AI2Client()

    def check_ai2_connection(self):
        return self.ai2.health_check()

    def analyze_sensor_data(self, sensor_data):
        """
        Mengirim data sensor ke AI 2 dan menerima hasil deteksi.
        """

        required_fields = [
            "suhu",
            "kelembaban",
            "pm10",
            "pm25",
            "barometer"
        ]

        if not isinstance(sensor_data, dict):
            raise ValueError("Data sensor harus berupa dictionary")

        missing_fields = [
            field for field in required_fields
            if field not in sensor_data
        ]

        if missing_fields:
            raise ValueError(
                f"Parameter sensor belum lengkap: {missing_fields}"
            )

        result = self.ai2.detect_anomaly(sensor_data)

        return {
            "source": "AI2",
            "status": "success",
            "result": result
        }
