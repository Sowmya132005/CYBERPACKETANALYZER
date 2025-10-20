# CyberPacketAnalyzer

A simple Network Packet Sniffer & Intrusion Log Analyzer.

**What it does**
- Captures live network packets using `scapy`
- Logs packet metadata into an SQLite database
- Detects simple suspicious patterns (high packet rate from same IP)
- Shows packets and alerts on a Flask dashboard

**Quick start (local)**
1. Create virtualenv and activate:
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   ```
2. Install:
   ```bash
   pip install -r requirements.txt
   ```
3. Run (requires root/administrator to capture packets):
   ```bash
   sudo python app.py
   ```
4. Open in browser: `http://127.0.0.1:5000`

**Notes**
- Run on your own machine or in an authorized lab only.
- To run inside Docker, see the `Dockerfile`.
