def detect_emergency(speed, brake_force):
    if speed > 60 and brake_force > 80:
        return True, "Sudden braking detected at high speed!"
    elif speed > 100:
        return True, "Overspeeding detected!"
    else:
        return False, "Normal driving behavior."

# === 2. backend/database/db.py ===
import sqlite3
import os

DB_PATH = 'backend/database/emergency_logs.db'

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS alerts (id INTEGER PRIMARY KEY, speed REAL, brake_force REAL, status TEXT, message TEXT, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

def log_alert(speed, brake_force, status, message):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('INSERT INTO alerts (speed, brake_force, status, message) VALUES (?, ?, ?, ?)', (speed, brake_force, status, message))
    conn.commit()
    conn.close()
