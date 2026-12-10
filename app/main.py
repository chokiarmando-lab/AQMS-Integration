
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "success",
        "message": "AQMS Integration Layer is running"
    }), 200


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "success",
        "service": "AQMS Integration Layer",
        "health": "OK"
    }), 200


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
