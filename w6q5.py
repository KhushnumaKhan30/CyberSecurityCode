# Simplified Feistel Cipher

def F(right, key):
    return right ^ key   # XOR operation

def feistel(left, right, key):

    new_left = right
    new_right = left ^ F(right, key)

    return new_left, new_right


# Example values
left = 10
right = 20
key = 5

print("Original:", left, right)

left, right = feistel(left, right, key)

print("Encrypted:", left, right)