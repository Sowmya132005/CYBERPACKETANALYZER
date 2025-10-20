from flask import Flask, render_template, jsonify
from sniffer.db import init_db, get_all_packets, get_alerts
import threading
from sniffer.capture import start_sniffer

app = Flask(__name__)
init_db()

@app.route('/')
def index():
    packets = get_all_packets(limit=50)
    return render_template('index.html', packets=packets)

@app.route('/alerts')
def alerts():
    alerts = get_alerts(limit=50)
    return render_template('alerts.html', alerts=alerts)

@app.route('/api/alerts')
def api_alerts():
    return jsonify(get_alerts(limit=200))

if __name__ == '__main__':
    # start sniffer in background thread (daemon so it exits with the app)
    t = threading.Thread(target=start_sniffer, daemon=True)
    t.start()
    app.run(host='0.0.0.0', port=5000, debug=True)
