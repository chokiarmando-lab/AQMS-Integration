
import os

import requests
from dotenv import load_dotenv

load_dotenv()


class AI2Client:
    def __init__(self):
        self.base_url = os.getenv(
            "AI2_BASE_URL",
            "http://127.0.0.1:5001"
        ).rstrip("/")

        self.timeout = 10

    def _send_request(self, method, endpoint, payload=None):
        url = f"{self.base_url}{endpoint}"

        try:
            response = requests.request(
                method=method,
                url=url,
                json=payload,
                timeout=self.timeout
            )

            response.raise_for_status()
            return response.json()

        except requests.exceptions.Timeout:
            raise Exception("AI 2 request timeout")

        except requests.exceptions.ConnectionError:
            raise Exception("Tidak dapat terhubung ke layanan AI 2")

        except requests.exceptions.HTTPError as error:
            raise Exception(
                f"AI 2 HTTP error: {error.response.status_code}"
            )

        except requests.exceptions.JSONDecodeError:
            raise Exception("Respons AI 2 bukan format JSON yang valid")

        except requests.exceptions.RequestException as error:
            raise Exception(f"AI 2 request failed: {error}")

    def health_check(self):
        return self._send_request(
            "GET",
            "/api/health"
        )

    def detect_anomaly(self, sensor_data):
        return self._send_request(
            "POST",
            "/api/detect",
            payload=sensor_data
        )

    def get_model_info(self):
        return self._send_request(
            "GET",
            "/api/model-info"
        )
