import numpy as np
import time

last_time = time.time()


def extract_features(pkt, feature_order):
    global last_time

    now = time.time()
    delta = now - last_time
    last_time = now

    proto = 0
    if pkt.haslayer("TCP"):
        proto = 6
    elif pkt.haslayer("UDP"):
        proto = 17
    elif pkt.haslayer("ICMP"):
        proto = 1

    tcp = pkt.getlayer("TCP")

    feature_map = {
        "flow_duration": delta,
        "Header_Length": len(pkt),
        "Protocol Type": proto,
        "Rate": 1.0 / (delta + 1e-6),
        "Srate": 1.0 / (delta + 1e-6),

        "syn_flag_number": int(tcp.flags.S) if tcp else 0,
        "ack_flag_number": int(tcp.flags.A) if tcp else 0,

        "ack_count": int(tcp.flags.A) if tcp else 0,
        "syn_count": int(tcp.flags.S) if tcp else 0,
        "fin_count": int(tcp.flags.F) if tcp else 0,
        "urg_count": int(tcp.flags.U) if tcp else 0,
        "rst_count": int(tcp.flags.R) if tcp else 0,

        "TCP": int(pkt.haslayer("TCP")),
        "UDP": int(pkt.haslayer("UDP")),
        "ICMP": int(pkt.haslayer("ICMP")),

        "Tot sum": len(pkt),
        "Min": len(pkt),
        "Max": len(pkt),
        "AVG": len(pkt),
        "Std": 0,

        "Tot size": len(pkt),
        "IAT": delta,
        "Magnitue": len(pkt),
        "Radius": len(pkt),
        "Covariance": 0
    }

    return np.array([feature_map.get(f, 0) for f in feature_order], dtype=float)
