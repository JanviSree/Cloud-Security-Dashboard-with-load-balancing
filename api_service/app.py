from flask import Flask, jsonify
import os

app = Flask(__name__)

SERVICE_NAME = os.environ.get("SERVICE_NAME", "API-Service")

@app.route("/data")
def data():
    return jsonify({"service": SERVICE_NAME, "data": [1, 2, 3, 4, 5]})

if __name__ == "__main__":
    # Listen on all interfaces so other containers can reach it
    app.run(host="0.0.0.0", port=5000)
