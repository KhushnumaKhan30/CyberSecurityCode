import re

# List of common weak passwords
common_passwords = [
    "123456", "password", "123456789", "12345",
    "12345678", "qwerty", "abc123", "password1",
    "admin", "letmein"
]

def check_password_strength(password):
    score = 0
    remarks = []

    # Check if password is common
    if password.lower() in common_passwords:
        return "Very Weak", ["Password is too common."]

    # Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        remarks.append("Password is too short (minimum 8 characters recommended).")

    # Character complexity checks
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        remarks.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        remarks.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        remarks.append("Add at least one digit.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        remarks.append("Add at least one special character.")

    # Repeated character check
    if re.search(r"(.)\1\1", password):
        remarks.append("Avoid repeated characters (e.g., aaa, 111).")
        score -= 1

    # Sequential pattern check
    if "123" in password or "abc" in password.lower():
        remarks.append("Avoid sequential patterns (e.g., 123, abc).")
        score -= 1

    # Final strength rating
    if score >= 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Moderate"
    elif score >= 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return strength, remarks


# 🔹 Take password input from user
password = input("Enter your password to check strength: ")

strength, feedback = check_password_strength(password)

print("\nPassword Strength:", strength)

if feedback:
    print("Suggestions:")
    for f in feedback:
        print("-", f)

