# Caesar Cipher

text = input("Enter text: ")
shift = int(input("Enter shift value: "))

text=text.lower()

# Encryption
encrypted = ""
for ch in text:
    if ch.isalpha():
        encrypted += chr((ord(ch) + shift - 97) % 26 + 97)
    else:
        encrypted += ch 

print("Encrypted Text:", encrypted)

# Decryption
decrypted = ""
for ch in encrypted:
    if ch.isalpha():
        decrypted += chr((ord(ch) - shift - 97) % 26 + 97)
    else:
        decrypted += ch

print("Decrypted Text:", decrypted)