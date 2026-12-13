
import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).resolve().parent.parent / "packets.db"


def get_connection():
    return sqlite3.connect(DB_FILE)


def init_db():
    conn = get_connection()
    try:
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS packets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                src TEXT,
                dst TEXT,
                sport TEXT,
                dport TEXT,
                proto TEXT,
                alert TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()
    finally:
        conn.close()


def log_packet(src, dst, sport, dport, proto, alert=None):
    conn = get_connection()
    try:
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO packets
            (src, dst, sport, dport, proto, alert)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (src, dst, sport, dport, proto, alert))

        conn.commit()
    finally:
        conn.close()


def get_all_packets(limit=100):
    conn = get_connection()
    try:
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM packets ORDER BY id DESC LIMIT ?",
            (max(1, int(limit)),)
        )

        return cur.fetchall()
    finally:
        conn.close()


def get_alerts(limit=50):
    conn = get_connection()
    try:
        cur = conn.cursor()

        cur.execute("""
            SELECT * FROM packets
            WHERE alert IS NOT NULL AND alert != ''
            ORDER BY id DESC
            LIMIT ?
        """, (max(1, int(limit)),))

        return cur.fetchall()
    finally:
        conn.close()
