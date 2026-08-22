import requests
from flask import Flask, request, jsonify
import os
from datetime import datetime
from LangChainCaller import generate_greeting

app = Flask(__name__)
MEDIA_DIR = "media"
os.makedirs(MEDIA_DIR, exist_ok=True)

# 🔹 Health / Ping Endpoint
@app.route("/ping", methods=["GET"])
def ping():
    return jsonify({
        "status": "ok",
        "service": "LangChain Flask API",
        "timestamp": datetime.utcnow().isoformat()
    }), 200


@app.route("/api/greet", methods=["POST"])
def greet_user():
    # 1. Parse incoming JSON body
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"status": "error", "message": "Invalid or missing JSON payload"}), 400

    name = data.get("name")

    # 2. Validate input
    if not name or not isinstance(name, str) or not name.strip():
        return jsonify({"status": "error", "message": "Field 'name' is required and must be a non-empty string"}), 400

    # 3. Call the LangChain service
    greeting = generate_greeting(name)

    # 4. Return response
    if greeting is None:
        return jsonify({"status": "error", "message": "Failed to generate greeting"}), 500

    return jsonify({
        "status": "success",
        "data": {
            "name": name.strip(),
            "greeting": greeting
        }
    }), 200

if __name__ == "__main__":
    app.run(port=9090, debug=True)
