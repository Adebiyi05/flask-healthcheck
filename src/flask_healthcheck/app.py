from flask import Flask, jsonify
import time
import sqlite3

# Create Flask app
app = Flask(__name__)
start_time = time.time()
DB_PATH = "health.db"

# Create a simple SQLite database table (if it doesn't exist)
conn = sqlite3.connect(DB_PATH)
conn.execute("CREATE TABLE IF NOT EXISTS test (id INTEGER PRIMARY KEY)")
conn.close()

# Function to check database connectivity
def check_database():
    try:
        conn = sqlite3.connect(DB_PATH, timeout=2)
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        conn.close()
        return True
    except:
        return False

# Health endpoint
@app.route("/health")
def health():
    return jsonify(status="UP"), 200

# Liveness endpoint
@app.route("/live")
def live():
    return jsonify(status="ALIVE"), 200

# Readiness endpoint (includes database check)
@app.route("/ready")
def ready():
    uptime = time.time() - start_time
    if uptime < 5:
        return jsonify(status="NOT_READY"), 503

    if check_database():
        return jsonify(status="READY", database="UP"), 200
    else:
        return jsonify(status="NOT_READY", database="DOWN"), 503

# Run the app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

