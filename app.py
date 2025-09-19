# app.py
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Server is running! Send POST requests to /listen."

@app.route("/listen", methods=["POST"])
def listen():
    try:
        data = request.get_json(force=True, silent=True) or {}
        print("📩 Incoming Request:", data)  # This will show up in Render logs
        return jsonify({
            "status": "success",
            "received": data
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400


if __name__ == "__main__":
    # Render sets PORT as an environment variable
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

