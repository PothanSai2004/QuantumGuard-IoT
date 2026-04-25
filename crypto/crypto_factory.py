from crypto.pqc_crypto import HybridCrypto
from crypto.classical_crypto import ClassicalCrypto

CRYPTO_TYPE = "pqc"   # change to classical anytime


def get_crypto():
    if CRYPTO_TYPE == "pqc":
        return HybridCrypto()
    else:
        return ClassicalCrypto()
