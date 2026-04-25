# from crypto.pqc_crypto import *

# key = hybrid_key_exchange()

# msg = {"alert": "DDoS detected"}

# enc = encrypt_data(msg, key)
# sig = sign_data(enc)

# print("Encrypted:", enc[:20])
# print("Signature:", sig[:20])

# print("Verify:", verify_data(enc, sig))

# dec = decrypt_data(enc, key)
# print("Decrypted:", dec)

from crypto.pqc_crypto import HybridCrypto

a = HybridCrypto()
b = HybridCrypto()

keyA = a.derive_shared_key(b.public_key)
keyB = b.derive_shared_key(a.public_key)

msg = b"IDS Alert: DDoS detected"

cipher = a.encrypt(keyA, msg)
plain = b.decrypt(keyB, cipher)

sig = a.sign(msg)

print("Decrypted:", plain)
print("Verified:", a.verify(sig, msg))
