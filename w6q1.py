# XOR Encryption and Decryption

text = "Cyber Security"
keys = [0, 1, 5]

for key in keys:
    print("\nUsing Key:", key)

    # Encryption
    encrypted = ""
    for ch in text:
        encrypted += chr(ord(ch) ^ key)

    print("Encrypted Text:", encrypted)

    # Decryption
    decrypted = ""
    for ch in encrypted:
        decrypted += chr(ord(ch) ^ key)

    print("Decrypted Text:", decrypted)