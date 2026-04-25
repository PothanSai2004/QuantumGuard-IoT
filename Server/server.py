import socket
import json
from pathlib import Path
from crypto.crypto_factory import get_crypto

HOST = "0.0.0.0"
PORT = 9000

crypto = get_crypto()

LOG_FILE = Path("alerts.jsonl")
METRIC_FILE = Path("metrics.json")


metrics = {
    "decrypt_success": 0,
    "decrypt_fail": 0,
    "handshake_success": 0
}


def recv_exact(conn, n):
    data = b""
    while len(data) < n:
        packet = conn.recv(n - len(data))
        if not packet:
            return None
        data += packet
    return data


sock = socket.socket()
sock.bind((HOST, PORT))
sock.listen(5)

print("Server listening on port 9000...")


while True:
    conn, addr = sock.accept()
    print("Agent connected:", addr)

    try:
        # handshake
        size = int.from_bytes(conn.recv(2), "big")
        client_pub = conn.recv(size)

        my_pub = crypto.export_public_bytes()
        conn.sendall(len(my_pub).to_bytes(2, "big") + my_pub)

        crypto.derive_shared_key(client_pub)
        metrics["handshake_success"] += 1

        print("Secure session established ✓")

        while True:
            size_bytes = recv_exact(conn, 4)
            if not size_bytes:
                break

            size = int.from_bytes(size_bytes, "big")
            encrypted = recv_exact(conn, size)

            try:
                msg = crypto.decrypt(encrypted)
                metrics["decrypt_success"] += 1

            except Exception:
                metrics["decrypt_fail"] += 1
                continue

            data = json.loads(msg)

            if data.get("type") == "alert":
                with open(LOG_FILE, "a") as f:
                    f.write(json.dumps(data) + "\n")

            elif data.get("type") == "telemetry":
                with open(METRIC_FILE, "w") as f:
                    json.dump(data["metrics"], f)

    except Exception as e:
        print("Connection closed:", e)

    finally:
        conn.close()
