from scapy.all import IP, TCP, UDP
from sniffer.analyzer import analyze_packet


def test_analyze_tcp_packet():
    packet = IP(src="10.0.0.1", dst="10.0.0.2") / TCP(
        sport=12345, dport=80
    )

    src, dst, sport, dport, proto, alert = analyze_packet(packet)

    assert src == "10.0.0.1"
    assert dst == "10.0.0.2"
    assert sport == 12345
    assert dport == 80
    assert proto == "TCP"


def test_analyze_udp_packet():
    packet = IP(src="10.0.0.3", dst="10.0.0.4") / UDP(
        sport=54321, dport=53
    )

    src, dst, sport, dport, proto, alert = analyze_packet(packet)

    assert src == "10.0.0.3"
    assert dst == "10.0.0.4"
    assert sport == 54321
    assert dport == 53
    assert proto == "UDP"
