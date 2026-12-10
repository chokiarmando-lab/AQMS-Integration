
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "service": "AI 2",
        "health": "OK"
    })


@app.route("/api/detect", methods=["POST"])
def detect():
    sensor_data = request.get_json()

    return jsonify({
        "status": "success",
        "data": {
            "device_id": sensor_data.get("device_id"),
            "kategori_hybrid": "Anomali",
            "severity_score": 25.5,
            "severity_level": "Sedang",
            "metode_deteksi": "Rule-Based + AI"
        }
    })


@app.route("/api/model-info", methods=["GET"])
def model_info():
    return jsonify({
        "status": "success",
        "model": "Isolation Forest + Rule-Based"
    })


if __name__ == "__main__":
    app.run(port=5001, debug=True)
