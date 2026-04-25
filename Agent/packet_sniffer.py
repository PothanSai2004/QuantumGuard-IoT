from scapy.all import sniff


def capture_packets(callback, iface=None):
    print("Sniffer active... generating live traffic")

    sniff(
        iface=iface,
        prn=callback,
        store=False,
        # filter="ip"
    )
