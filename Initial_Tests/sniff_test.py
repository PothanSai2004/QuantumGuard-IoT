from scapy.all import sniff

print("Testing Npcap connection... Please browse a website to generate traffic.")

# This will capture 3 packets from any interface
# 'prn' tells it to print a summary of each packet it finds
pkts = sniff(count=3, prn=lambda x: x.summary())

print("\nCapture successful! Npcap is working perfectly with your .venv.")