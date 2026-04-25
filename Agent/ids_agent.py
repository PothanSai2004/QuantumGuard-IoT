# import json
# import time
# import numpy as np
# import joblib
# import tensorflow as tf
# from pathlib import Path

# from Agent.packet_sniffer import capture_packets
# from Agent.feature_extractor import extract_features
# from crypto.pqc_crypto import HybridCrypto
# from Agent.custom_layers import EnhancedAttention

# # =========================================================
# # PATH SETUP
# # =========================================================
# BASE = Path("Model_Keras")

# MODEL_PATH = BASE / "final_coevo_iot_ids_model.keras"
# SCALER_PATH = BASE / "scaler.pkl"
# LABEL_PATH = BASE / "label_encoder.pkl"
# FEATURES_PATH = BASE / "features.json"


# # =========================================================
# # LOAD ARTIFACTS
# # =========================================================
# print("Loading IDS artifacts...")

# model = tf.keras.models.load_model(
#     MODEL_PATH,
#     compile=False,
#     custom_objects={"EnhancedAttention": EnhancedAttention}
# )

# scaler = joblib.load(SCALER_PATH)
# label_encoder = joblib.load(LABEL_PATH)

# with open(FEATURES_PATH) as f:
#     FEATURE_ORDER = json.load(f)

# print("Model loaded ✓")


# # =========================================================
# # PQC CRYPTO INIT
# # =========================================================
# crypto = HybridCrypto()
# shared_key = crypto.derive_shared_key(crypto.public_key)

# print("Hybrid PQC crypto initialized ✓")


# # =========================================================
# # REAL-TIME INFERENCE
# # =========================================================
# def process_packet(pkt):
#     try:
#         features = extract_features(pkt, FEATURE_ORDER)

#         x = scaler.transform([features])

#         pred = model.predict(x, verbose=0)

#         cls = int(np.argmax(pred))
#         conf = float(np.max(pred))

#         label = label_encoder.inverse_transform([cls])[0]

#         if label != "Benign":
#             alert = {
#                 "timestamp": time.time(),
#                 "label": label,
#                 "confidence": round(conf, 4)
#             }

#             encrypted = crypto.encrypt(shared_key, json.dumps(alert).encode())

#             print(f"[ALERT] {alert}")
#             print("Encrypted →", encrypted[:20], "...")

#     except Exception as e:
#         print("Packet processing error:", e)


# # =========================================================
# # START CAPTURE
# # =========================================================
# print("Starting IDS Agent... Listening for packets\n")
# capture_packets(process_packet)

# V2=========================================================================
# import json
# import time
# import socket
# import numpy as np
# import joblib
# import tensorflow as tf
# from pathlib import Path

# from Agent.packet_sniffer import capture_packets
# from Agent.feature_extractor import extract_features
# from crypto.pqc_crypto import HybridCrypto
# from Agent.custom_layers import EnhancedAttention


# SERVER_HOST = "127.0.0.1"
# SERVER_PORT = 9000

# BASE = Path("Model_Keras")

# MODEL_PATH = BASE / "final_coevo_iot_ids_model.keras"
# SCALER_PATH = BASE / "scaler.pkl"
# LABEL_PATH = BASE / "label_encoder.pkl"
# FEATURES_PATH = BASE / "features.json"


# # =========================================================
# # LOAD MODEL
# # =========================================================
# print("Loading IDS artifacts...")

# model = tf.keras.models.load_model(
#     MODEL_PATH,
#     compile=False,
#     custom_objects={"EnhancedAttention": EnhancedAttention}
# )

# scaler = joblib.load(SCALER_PATH)
# label_encoder = joblib.load(LABEL_PATH)

# with open(FEATURES_PATH) as f:
#     FEATURE_ORDER = json.load(f)

# print("Model loaded ✓")


# # =========================================================
# # CRYPTO
# # =========================================================
# crypto = HybridCrypto()
# print("Hybrid PQC crypto initialized ✓")


# # =========================================================
# # CONNECT SERVER
# # =========================================================
# sock = socket.socket()
# sock.connect((SERVER_HOST, SERVER_PORT))
# print("Connected to server ✓")


# # =========================================================
# # HANDSHAKE
# # =========================================================
# my_pub = crypto.export_public_bytes()
# sock.sendall(len(my_pub).to_bytes(2, "big") + my_pub)

# size = int.from_bytes(sock.recv(2), "big")
# server_pub = sock.recv(size)

# crypto.derive_shared_key(server_pub)

# print("Secure session established ✓")


# # =========================================================
# # SEND HELPER
# # =========================================================
# def send_encrypted(payload: dict):
#     raw = json.dumps(payload).encode()

#     encrypted = crypto.encrypt(raw)

#     print("Encrypted →", encrypted[:20], "...")

#     size = len(encrypted).to_bytes(4, "big")
#     sock.sendall(size + encrypted)


# # =========================================================
# # INFERENCE
# # =========================================================
# def process_packet(pkt):
#     try:
#         features = extract_features(pkt, FEATURE_ORDER)

#         x = scaler.transform([features])
#         pred = model.predict(x, verbose=0)

#         cls = int(np.argmax(pred))
#         conf = float(np.max(pred))

#         label = label_encoder.inverse_transform([cls])[0]

#         if label != "Benign":

#             src = getattr(pkt, "src", "NA")
#             dst = getattr(pkt, "dst", "NA")

#             alert = {
#                 "timestamp": time.time(),
#                 "src_ip": src,
#                 "dst_ip": dst,
#                 "label": label,
#                 "confidence": round(conf, 4)
#             }

#             print("[ALERT]", alert)

#             send_encrypted(alert)

#     except Exception as e:
#         print("Packet processing error:", e)


# print("Starting IDS Agent...")
# capture_packets(process_packet)


# V3==================================================================
import json
import time
import socket
import numpy as np
import joblib
import tensorflow as tf
from pathlib import Path

from Agent.packet_sniffer import capture_packets
from Agent.feature_extractor import extract_features
from crypto.pqc_crypto import HybridCrypto
from Agent.custom_layers import EnhancedAttention


SERVER_HOST = "127.0.0.1"
SERVER_PORT = 9000

BASE = Path("Model_Keras")

MODEL_PATH = BASE / "final_coevo_iot_ids_model.keras"
SCALER_PATH = BASE / "scaler.pkl"
LABEL_PATH = BASE / "label_encoder.pkl"
FEATURES_PATH = BASE / "features.json"


# =========================================================
# TELEMETRY
# =========================================================
metrics = {
    "packets_sent": 0,
    "encrypt_success": 0,
    "encrypt_fail": 0,
    "handshake_success": 0
}

last_metrics_time = time.time()


# =========================================================
# LOAD MODEL
# =========================================================
print("Loading IDS artifacts...")

model = tf.keras.models.load_model(
    MODEL_PATH,
    compile=False,
    custom_objects={"EnhancedAttention": EnhancedAttention}
)

scaler = joblib.load(SCALER_PATH)
label_encoder = joblib.load(LABEL_PATH)

with open(FEATURES_PATH) as f:
    FEATURE_ORDER = json.load(f)

print("Model loaded ✓")


# =========================================================
# CRYPTO
# =========================================================
crypto = HybridCrypto()
print("Hybrid PQC crypto initialized ✓")


# =========================================================
# CONNECT SERVER
# =========================================================
sock = socket.socket()
sock.connect((SERVER_HOST, SERVER_PORT))
print("Connected to server ✓")


# =========================================================
# HANDSHAKE
# =========================================================
my_pub = crypto.export_public_bytes()
sock.sendall(len(my_pub).to_bytes(2, "big") + my_pub)

size = int.from_bytes(sock.recv(2), "big")
server_pub = sock.recv(size)

crypto.derive_shared_key(server_pub)
metrics["handshake_success"] += 1

print("Secure session established ✓")


# =========================================================
# SEND HELPER
# =========================================================
def send_encrypted(payload: dict):
    try:
        raw = json.dumps(payload).encode()

        encrypted = crypto.encrypt(raw)

        size = len(encrypted).to_bytes(4, "big")
        sock.sendall(size + encrypted)

        metrics["packets_sent"] += 1
        metrics["encrypt_success"] += 1

    except Exception:
        metrics["encrypt_fail"] += 1


# =========================================================
# TELEMETRY SENDER
# =========================================================
def send_metrics():
    send_encrypted({
        "type": "telemetry",
        "metrics": metrics
    })


# =========================================================
# INFERENCE
# =========================================================
def process_packet(pkt):
    global last_metrics_time

    try:
        features = extract_features(pkt, FEATURE_ORDER)
        x = scaler.transform([features])
        pred = model.predict(x, verbose=0)

        cls = int(np.argmax(pred))
        conf = float(np.max(pred))
        label = label_encoder.inverse_transform([cls])[0]

        if label != "Benign":

            alert = {
                "type": "alert",
                "timestamp": time.time(),
                "src_ip": getattr(pkt, "src", "NA"),
                "dst_ip": getattr(pkt, "dst", "NA"),
                "label": label,
                "confidence": round(conf, 4)
            }

            print("[ALERT]", alert)
            send_encrypted(alert)

        # send telemetry every 5s
        if time.time() - last_metrics_time > 5:
            send_metrics()
            last_metrics_time = time.time()

    except Exception as e:
        print("Packet processing error:", e)


print("Starting IDS Agent...")
capture_packets(process_packet)
