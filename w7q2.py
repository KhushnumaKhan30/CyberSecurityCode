from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad, unpad

# Key (must be bytes)
key = b'secretkey'

# Create cipher object
cipher = Blowfish.new(key, Blowfish.MODE_ECB)

# Input text
text = input("Enter text: ").encode()

# Encryption
encrypted = cipher.encrypt(pad(text, Blowfish.block_size))
print("Encrypted:", encrypted)

# Decryption
decrypted = unpad(cipher.decrypt(encrypted), Blowfish.block_size)
print("Decrypted:", decrypted.decode())