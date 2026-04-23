#MAC
import hmac
import hashlib

key = b"secretkey"
message = b"hello world"

mac = hmac.new(key, message, hashlib.sha256).hexdigest()

print("MAC (HMAC):", mac)

# digital signature---

from hashlib import sha256

# Simple RSA-like simulation keys
p = 11
q = 17
n = p * q
phi = (p - 1) * (q - 1)

e = 7
d = pow(e, -1, phi)

message = "hello world"

# Hash message
msg_hash = int(sha256(message.encode()).hexdigest(), 16) % n

# Signature (private key)
signature = pow(msg_hash, d, n)

# Verification (public key)
verify = pow(signature, e, n)

print("Message Hash:", msg_hash)
print("Signature:", signature)
print("Verified Hash:", verify)

print("Valid Signature?", msg_hash == verify)