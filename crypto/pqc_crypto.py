# import oqs
# import hashlib
# import os
# import json
# from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# # -----------------------------
# # Hybrid Key Exchange
# # -----------------------------
# def hybrid_key_exchange():
#     kem = oqs.KeyEncapsulation("Kyber768")

#     public_key = kem.generate_keypair()
#     ciphertext, pq_secret = kem.encap_secret(public_key)

#     classical_secret = os.urandom(32)

#     session_key = hashlib.sha256(classical_secret + pq_secret).digest()

#     return session_key


# # -----------------------------
# # Encryption
# # -----------------------------
# def encrypt_data(data, key):
#     aes = AESGCM(key)
#     nonce = os.urandom(12)
#     ct = aes.encrypt(nonce, json.dumps(data).encode(), None)
#     return nonce + ct


# def decrypt_data(ciphertext, key):
#     aes = AESGCM(key)
#     nonce = ciphertext[:12]
#     ct = ciphertext[12:]
#     return aes.decrypt(nonce, ct, None)


# # -----------------------------
# # Dilithium Signature
# # -----------------------------
# signer = oqs.Signature("Dilithium2")
# public_key = signer.generate_keypair()

# def sign_data(data):
#     return signer.sign(data)

# def verify_data(data, sig):
#     return signer.verify(data, sig, public_key)


# # -----------------------------
# # Hash-chained logging
# # -----------------------------
# last_hash = b''

# def secure_log(entry):
#     global last_hash
#     h = hashlib.sha3_256(last_hash + entry.encode()).digest()
#     last_hash = h
#     return h.hex()

# crypto/pqc_crypto.py
import os
from cryptography.hazmat.primitives.asymmetric import x25519, ed25519
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class HybridCrypto:

    def __init__(self):
        self.private_key = x25519.X25519PrivateKey.generate()
        self.public_key = self.private_key.public_key()

        self.sign_key = ed25519.Ed25519PrivateKey.generate()
        self.verify_key = self.sign_key.public_key()

        self.session_key = None

    # --------------------------------------------------
    # KEY EXCHANGE (IMPORTANT)
    # --------------------------------------------------
    def export_public_bytes(self):
        return self.public_key.public_bytes_raw()

    def import_public_bytes(self, data):
        return x25519.X25519PublicKey.from_public_bytes(data)

    def derive_shared_key(self, peer_public_bytes):
        peer = self.import_public_bytes(peer_public_bytes)

        shared = self.private_key.exchange(peer)

        hkdf = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b"ids-session"
        )

        self.session_key = hkdf.derive(shared)
        return self.session_key

    # --------------------------------------------------
    # ENCRYPT / DECRYPT
    # --------------------------------------------------
    def encrypt(self, data: bytes):
        nonce = os.urandom(12)
        aes = AESGCM(self.session_key)
        return nonce + aes.encrypt(nonce, data, None)

    def decrypt(self, ciphertext: bytes):
        nonce = ciphertext[:12]
        ct = ciphertext[12:]
        aes = AESGCM(self.session_key)
        return aes.decrypt(nonce, ct, None)

    # --------------------------------------------------
    # SIGNATURE
    # --------------------------------------------------
    def sign(self, data):
        return self.sign_key.sign(data)

    def verify(self, signature, data):
        self.verify_key.verify(signature, data)
