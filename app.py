
from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/stats")
def stats():
    return jsonify({
        "threats_detected": 128,
        "active_alerts": 7,
        "network_activity": "Healthy",
        "system_health": "98%"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
