# Elliptic Curve Cryptography in SageMath

# Define field
p = 17
F = FiniteField(p)

# Define elliptic curve: y^2 = x^3 + ax + b
a = 2
b = 2
E = EllipticCurve(F, [a, b])

print("Elliptic Curve:", E)

# Define base point G
G = E(5, 1)
print("Base Point G:", G)

# Private keys
dA = 3   # Alice
dB = 5   # Bob

# Public keys
QA = dA * G
QB = dB * G

print("Public Key of Alice:", QA)
print("Public Key of Bob:", QB)

# Shared secret
SA = dA * QB
SB = dB * QA

print("Shared Secret (Alice):", SA)
print("Shared Secret (Bob):", SB)