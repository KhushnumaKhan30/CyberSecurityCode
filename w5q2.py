import itertools
import time

def brute_force_numeric(password):
    digits = "0123456789"
    length = len(password)
    attempts = 0
    start_time = time.time()

    print(f"\nAttempting to crack {length}-digit password...")

    for combination in itertools.product(digits, repeat=length):
        attempts += 1
        guess = ''.join(combination)

        if guess == password:
            end_time = time.time()
            print(f"\nPassword cracked: {guess}")
            print(f"Total attempts: {attempts}")
            print(f"Time taken: {end_time - start_time:.4f} seconds")
            return

    print("Password not found.")


# Test passwords (Change as needed)
brute_force_numeric("1234")     # 4-digit
brute_force_numeric("123456")   # 6-digit
brute_force_numeric("12345678") # 8-digit
