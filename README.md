# Flask HealthCheck

A lightweight Python package that provides REST endpoints to monitor the status of your application and database. Built with **Flask**, it can be installed via **pip** and integrated into any Python project.

---

## Features

- **/live** → Alive check (returns `ALIVE`)  
- **/ready** → Readiness check (checks database connectivity)  
- **/health** → Overall health status combining live and ready endpoints  

---

## Installation

Clone the repository and install the package in editable mode:

```bash
git clone https://github.com/Adebiyi05/flask-healthcheck.git
cd flask-healthcheck
python -m venv venv
source venv/bin/activate
pip install -e .

Usage
python src/flask_healthcheck/app.py
By default, the server will run on port 5000. Access the endpoints:

curl http://localhost:5000/live
curl http://localhost:5000/ready
curl http://localhost:5000/health


You should see JSON responses like:

{"status": "ALIVE"}
{"status": "UP"}
{"live": "ALIVE", "ready": "UP"}

Database Integration

The /ready endpoint can be extended to check database connectivity.
Currently, it uses a placeholder function in app.py:
def check_database():
    return True  # Replace with actual database logic
import sqlite3

def check_database():
    try:
        conn = sqlite3.connect("health.db")
        conn.close()
        return True
    except Exception:
        return False

Project Structure


flask-healthcheck/
├── src/
│   └── flask_healthcheck/
│       ├── __init__.py
│       └── app.py
├── pyproject.toml
├── README.md
├── .gitignore
├── venv/           # ignored
└── health.db       # ignored

MIT License

---

### ✅ Instructions to use:

1. Open `nano README.md`:

```bash
nano README.md

