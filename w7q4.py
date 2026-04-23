# User Input
p = int(input("Enter prime number (p): "))
g = int(input("Enter base (g): "))

a = int(input("Enter private key of Alice: "))
b = int(input("Enter private key of Bob: "))

# Public keys
X = (g ** a) % p
Y = (g ** b) % p

print("Public key of Alice:", X)
print("Public key of Bob:", Y)

# Shared secret
key_A = (Y ** a) % p
key_B = (X ** b) % p

print("Shared key (Alice):", key_A)
print("Shared key (Bob):", key_B)