from scapy.all import sniff, IP, TCP, UDP
from sniffer.db import log_packet
from sniffer.analyzer import analyze_packet
import traceback

def process_packet(pkt):
    try:
        # attempt to extract IP layer info
        src = None; dst = None; sport = None; dport = None; proto = None; alert = None
        try:
            if IP in pkt:
                src = pkt[IP].src
                dst = pkt[IP].dst
        except Exception:
            pass

        src, dst, sport, dport, proto, alert = analyze_packet(pkt)

        # convert ports to str for DB
        sport_s = str(sport) if sport is not None else None
        dport_s = str(dport) if dport is not None else None

        log_packet(src, dst, sport_s, dport_s, proto, alert)
        if alert:
            print('[!] ALERT:', alert)
    except Exception as e:
        print('Error processing packet:', e)
        traceback.print_exc()

def start_sniffer():
    print('Starting sniffer (this may require sudo/root privileges)...')
    try:
        sniff(prn=process_packet, store=False)
    except PermissionError:
        print('Permission denied: packet capture typically requires root/admin privileges.')
    except Exception as e:
        print('Sniffer error:', e)
