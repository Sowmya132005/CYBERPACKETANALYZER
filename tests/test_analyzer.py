from sniffer.analyzer import analyze_packet

def test_analyze_packet_exists():
    class FakeLayer:
        src='1.1.1.1'
        dst='2.2.2.2'
        sport=1234
        dport=80
        name='TCP'
    class FakePkt:
        def haslayer(self, x):
            return False
        def lastlayer(self):
            return FakeLayer()
    pkt = FakePkt()
    src, dst, sport, dport, proto, alert = analyze_packet(pkt)
    assert src == '1.1.1.1' or src is None
    assert proto is not None
