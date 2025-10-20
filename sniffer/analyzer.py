from collections import defaultdict
import time

# keep recent timestamps per src ip
_recent = defaultdict(list)

def analyze_packet(pkt):
    # pkt is a scapy packet; this function extracts basic fields safely
    src = None
    dst = None
    sport = None
    dport = None
    proto = None
    alert = None

    try:
        if hasattr(pkt, 'src'):
            src = pkt.src
        elif pkt.haslayer('IP'):
            src = pkt['IP'].src
        if hasattr(pkt, 'dst'):
            dst = pkt.dst
        elif pkt.haslayer('IP'):
            dst = pkt['IP'].dst
    except Exception:
        pass

    # try ports and proto
    try:
        if pkt.haslayer('TCP'):
            sport = pkt['TCP'].sport
            dport = pkt['TCP'].dport
            proto = 'TCP'
        elif pkt.haslayer('UDP'):
            sport = pkt['UDP'].sport
            dport = pkt['UDP'].dport
            proto = 'UDP'
        else:
            proto = pkt.lastlayer().name if pkt.lastlayer() is not None else 'OTHER'
    except Exception:
        proto = 'UNKNOWN'

    # simple rate-based detection: >20 packets in last 10s => alert
    now = time.time()
    if src:
        _recent[src].append(now)
        # keep last 10 seconds
        _recent[src] = [t for t in _recent[src] if now - t < 10]
        if len(_recent[src]) > 20:
            alert = f'High packet rate from {src} ({len(_recent[src])} pkts in 10s)'

    return src, dst, sport, dport, proto, alert
