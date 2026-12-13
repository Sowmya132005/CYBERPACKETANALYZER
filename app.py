from flask import Flask, render_template, jsonify
from sniffer.db import init_db, get_all_packets, get_alerts
from sniffer.capture import start_sniffer
import threading

app = Flask(__name__)

# Initialize database
init_db()

# Dashboard route
@app.route('/')
def index():
    packets = get_all_packets(limit=50)
    return render_template('index.html', packets=packets)

# Alerts dashboard
@app.route('/alerts')
def alerts():
    alert_data = get_alerts(limit=50)
    return render_template('alerts.html', alerts=alert_data)

# Alerts API
@app.route('/api/alerts')
def api_alerts():
    return jsonify(get_alerts(limit=200))

# Start packet sniffer in background
def run_sniffer():
    thread = threading.Thread(
        target=start_sniffer,
        daemon=True
    )
    thread.start()

if __name__ == '__main__':
    run_sniffer()
    app.run(
        host='127.0.0.1',
        port=5000,
        debug=False,
        use_reloader=False
    )
