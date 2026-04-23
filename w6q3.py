# Playfair Cipher (Simple Encryption)

key = "MONARCHY"
alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

# Create key matrix
matrix = ""

for ch in key + alphabet:
    if ch not in matrix:
        matrix += ch

# Print matrix
print("Key Matrix:")
for i in range(0, 25, 5):
    print(matrix[i:i+5])

# Input text
text = input("Enter plaintext: ").upper().replace("J","I").replace(" ","")

# Create pairs
pairs = []
i = 0

while i < len(text):
    if i+1 < len(text) and text[i] != text[i+1]:
        pairs.append(text[i] + text[i+1])
        i += 2
    else:
        pairs.append(text[i] + "X")
        i += 1

cipher = ""

for pair in pairs:
    a = matrix.index(pair[0])
    b = matrix.index(pair[1])

    r1, c1 = divmod(a, 5)
    r2, c2 = divmod(b, 5)

    if r1 == r2:
        cipher += matrix[r1*5 + (c1+1)%5]
        cipher += matrix[r2*5 + (c2+1)%5]

    elif c1 == c2:
        cipher += matrix[((r1+1)%5)*5 + c1]
        cipher += matrix[((r2+1)%5)*5 + c2]

    else:
        cipher += matrix[r1*5 + c2]
        cipher += matrix[r2*5 + c1]

print("Encrypted Text:", cipher)