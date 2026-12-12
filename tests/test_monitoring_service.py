
import unittest
from unittest.mock import patch

from app.services.monitoring_service import MonitoringService


class TestMonitoringService(unittest.TestCase):

    @patch("app.services.monitoring_service.AI2Client")
    def test_analyze_sensor_data_success(self, mock_ai2):
        mock_ai2_instance = mock_ai2.return_value

        mock_ai2_instance.detect_anomaly.return_value = {
            "status": "success",
            "kategori": "Normal",
            "hybrid_anomaly": False
        }

        service = MonitoringService()

        sensor_data = {
            "suhu": 30.5,
            "kelembaban": 65,
            "pm10": 40,
            "pm25": 20,
            "barometer": 705
        }

        result = service.analyze_sensor_data(sensor_data)

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["source"], "AI2")
        self.assertFalse(
            result["result"]["hybrid_anomaly"]
        )

        mock_ai2_instance.detect_anomaly.assert_called_once_with(
            sensor_data
        )

    @patch("app.services.monitoring_service.AI2Client")
    def test_missing_sensor_parameter(self, mock_ai2):
        service = MonitoringService()

        sensor_data = {
            "suhu": 30.5,
            "kelembaban": 65,
            "pm10": 40
        }

        with self.assertRaises(ValueError):
            service.analyze_sensor_data(sensor_data)

        mock_ai2.return_value.detect_anomaly.assert_not_called()

    @patch("app.services.monitoring_service.AI2Client")
    def test_invalid_sensor_data_type(self, mock_ai2):
        service = MonitoringService()

        with self.assertRaises(ValueError):
            service.analyze_sensor_data("invalid data")

        mock_ai2.return_value.detect_anomaly.assert_not_called()


if __name__ == "__main__":
    unittest.main()
