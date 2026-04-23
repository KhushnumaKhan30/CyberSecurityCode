import hashlib

# Input text
text = input("Enter text: ")

# Convert to bytes
data = text.encode()

# Create MD5 hash
md5_hash = hashlib.md5(data)

# Get hexadecimal digest
digest = md5_hash.hexdigest()

print("MD5 Hash:", digest)