# CyberPacketAnalyzer

## Network Packet Sniffer & Intrusion Detection Dashboard
CyberPacketAnalyzer is a Python-based network monitoring and packet analysis tool designed to capture live network traffic, analyze packet metadata, identify suspicious traffic patterns, and display alerts through a web-based dashboard.

## Features

- Live Packet Capture: Captures network packets using Scapy.
- Packet Analysis: Extracts source IP, destination IP, source port, destination port, and protocol information.
- Traffic Monitoring: Stores packet metadata in an SQLite database.
- Suspicious Activity Detection: Identifies unusually high packet rates from a single source IP.
- Alert Management: Generates alerts for suspicious network activity.
- Web Dashboard: Displays captured packets and security alerts using Flask.
- REST API: Provides access to alert information through an API endpoint.

## Technologies Used

| Technology    | Purpose                |
| Python        | Core programming       |
| Scapy         | Network packet capture |
| Flask         | Web dashboard          |
| SQLite        | Packet storage         |
| HTML/CSS      | Dashboard interface    |
| Pytest        | Unit testing           |
| Docker        | Containerization       |

## Project Structure

```text
CyberPacketAnalyzer/
│
├── sniffer/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── capture.py
│   └── db.py
│
├── templates/
│   ├── alerts.html
│   └── index.html
│
├── tests/
│   └── test_analyzer.py
│
├── app.py
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sowmya132005/CYBERPACKETANALYZER.git
cd CYBERPACKETANALYZER
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

Run the application with administrator/root privileges when required for packet capture.

```bash
python app.py
```

### 5. Open the dashboard

Visit:

```text
http://127.0.0.1:5000
```

## Detection Logic

The analyzer monitors packet activity based on source IP addresses.

It identifies unusually high traffic rates when a source generates more than 20 packets within a 10-second observation window.

Detected activity is recorded as an alert and displayed on the dashboard.

## Testing

Run the unit tests using:

```bash
pytest -v
```

## Security and Ethical Usage

- Use only on networks you own or have permission to monitor.
- Packet capture may require administrator/root privileges.
- This project is intended for educational and authorized security monitoring purposes.

## Future Enhancements

- Advanced intrusion detection rules.
- MITRE ATT&CK technique mapping.
- Real-time traffic visualization.
- IP reputation checking.
- Improved anomaly detection using machine learning.
- SIEM integration.
