from twofish import Twofish

# Key (must be 16, 24, or 32 bytes)
key = b'secretkey1234567'   # 16 bytes

# Create cipher object
cipher = Twofish(key)

# Input text
text = input("Enter text: ").encode()

# Padding (make multiple of 16 bytes)
while len(text) % 16 != 0:
    text += b' '

# Encryption
encrypted = cipher.encrypt(text)
print("Encrypted:", encrypted)

# Decryption
decrypted = cipher.decrypt(encrypted)
print("Decrypted:", decrypted.decode().strip())

