import hashlib
import hmac
import os

ITERATIONS = 100_000


def hasher_pin(pin):
    sel = os.urandom(16)
    h = hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), sel, ITERATIONS)
    return sel.hex() + "$" + h.hex()


def verifier_hash(pin, stocke):
    sel_hex, hash_hex = stocke.split("$")
    sel = bytes.fromhex(sel_hex)
    h = hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), sel, ITERATIONS)
    return hmac.compare_digest(h.hex(), hash_hex)