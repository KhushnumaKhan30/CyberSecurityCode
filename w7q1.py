def better_hash(text):
    hash_value = 0
    
    for ch in text:
        hash_value = (hash_value * 31 + ord(ch)) % 1000
    
    return hash_value


text = input("Enter text: ")

print("Hash Value:", better_hash(text))