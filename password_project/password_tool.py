import random
import string


def check_password_strength(password: str):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 1
    else:
        feedback.append("Use at least 12 characters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Add special characters.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback


def generate_password(length: int = 16):
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")

    all_chars = string.ascii_letters + string.digits + string.punctuation

    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation),
    ]

    password += [random.choice(all_chars) for _ in range(length - 4)]
    random.shuffle(password)
    return "".join(password)


def main():
    print("Password Strength Checker & Generator")
    print("1. Check password strength")
    print("2. Generate secure password")

    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "1":
        password = input("Enter a password to evaluate: ")
        strength, feedback = check_password_strength(password)
        print(f"\nStrength: {strength}")

        if feedback:
            print("Suggestions:")
            for item in feedback:
                print(f"- {item}")

    elif choice == "2":
        try:
            length = int(input("Enter desired password length: ").strip())
            password = generate_password(length)
            print(f"\nGenerated password: {password}")
        except ValueError as exc:
            print(f"Error: {exc}")

    else:
        print("Invalid option. Please run the program again and choose 1 or 2.")


if __name__ == "__main__":
    main()
