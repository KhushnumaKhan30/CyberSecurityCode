import hashlib

# Input text
text = input("Enter text: ")
data = text.encode()

# -------- SHA-1 --------
sha1 = hashlib.sha1(data).hexdigest()
print("SHA-1:", sha1)

# -------- SHA-2 (SHA-256) --------
sha2 = hashlib.sha256(data).hexdigest()
print("SHA-2 (SHA-256):", sha2)

# -------- SHA-3 --------
sha3 = hashlib.sha3_256(data).hexdigest()
print("SHA-3 (SHA3-256):", sha3)