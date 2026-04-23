import hashlib

# User Input
text = input("Enter text: ")

hash_object = hashlib.sha1(text.encode())
print("SHA-1 Digest:", hash_object.hexdigest())