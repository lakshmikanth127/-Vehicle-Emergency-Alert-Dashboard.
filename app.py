from flask import Flask, render_template, request
from emergency.detector import detect_emergency
from database.db import init_db, log_alert

app = Flask(__name__)
init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    alert = None
    if request.method == 'POST':
        speed = float(request.form['speed'])
        brake_force = float(request.form['brake_force'])
        is_emergency, message = detect_emergency(speed, brake_force)
        status = "Emergency" if is_emergency else "Normal"
        log_alert(speed, brake_force, status, message)
        alert = {
            "speed": speed,
            "brake_force": brake_force,
            "status": status,
            "message": message
        }
    return render_template('index.html', alert=alert)

if __name__ == '__main__':
    app.run(debug=True)
