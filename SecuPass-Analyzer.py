import re

COMMON_PASSWORD_FILE = "rockyou.txt"

def is_common_password(password, file_path):
    try:
        with open(file_path, "r", encoding="latin-1") as f:
            for line in f:
                if password.lower() == line.strip().lower():
                    return True
    except FileNotFoundError:
        print("rockyou.txt not found!")
        exit()
    return False

def check_complexity(password):
    score = 0
    feedback = []

    # Length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters")

    # Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Include numbers")

    # Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special characters")

    # Final strength
    if score <= 2:
        return "Weak ❌", feedback
    elif score <= 4:
        return "Medium ⚠️", feedback
    else:
        return "Strong ✅", []

# =========================
# MAIN FLOW
# =========================

password = input("Enter your password: ")

# Step 1: Check common password
if is_common_password(password, COMMON_PASSWORD_FILE):
    print("\nStrength: Very Weak ❌")
    print("Reason: Password found in rockyou.txt")
else:
    # Step 2: Check complexity
    strength, suggestions = check_complexity(password)

    print(f"\nStrength: {strength}")
    if suggestions:
        print("Suggestions:")
        for s in suggestions:
            print(f"- {s}")
