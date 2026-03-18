from flask import Flask, jsonify, request
import os

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Weather API is running",
        "version": "1.0.0"
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/weather")
def get_weather():
    city = request.args.get("city")
    if not city:
        return jsonify({"error": "Le parametre city est requis"}), 400

    return jsonify({
        "city": city,
        "temperature": 28,
        "description": "Ensoleille",
        "humidity": 65,
        "source": "demo"
    })


@app.route("/forecast")
def get_forecast():
    city = request.args.get("city")
    if not city:
        return jsonify({"error": "Le parametre city est requis"}), 400

    return jsonify({
        "city": city,
        "forecast": [
            {"day": "Demain", "temperature": 30, "description": "Nuageux"},
            {"day": "Apres-demain", "temperature": 27, "description": "Pluie"}
        ]
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)