
import string
import getpass

# List of commonly used passwords
COMMON_PASSWORDS = {
    "password", "password123", "123456", "12345678",
    "123456789", "qwerty", "admin", "welcome",
    "letmein", "iloveyou", "abc123", "password1"
}

# Predictable password patterns
COMMON_PATTERNS = [
    "123", "456", "789", "abc", "qwerty",
    "abcd", "111", "000", "password"
]


def assess_password(password):
    """Evaluate password strength and provide recommendations."""

    score = 0
    recommendations = []

    # Check password length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        recommendations.append("Use at least 12 characters.")
    else:
        recommendations.append("Increase password length.")

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        recommendations.append("Include uppercase letters.")

    # Check lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        recommendations.append("Include lowercase letters.")

    # Check numbers
    if any(char.isdigit() for char in password):
        score += 1
    else:
        recommendations.append("Include numbers.")

    # Check special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        recommendations.append("Include special characters.")

    # Check for commonly used passwords
    is_common = password.lower() in COMMON_PASSWORDS

    if is_common:
        recommendations.append("Avoid commonly used passwords.")

    # Check predictable patterns
    has_pattern = any(
        pattern in password.lower()
        for pattern in COMMON_PATTERNS
    )

    if has_pattern:
        score -= 1
        recommendations.append("Avoid predictable patterns.")

    # Check repeated consecutive characters
    has_repetition = any(
        password[i] == password[i + 1] == password[i + 2]
        for i in range(len(password) - 2)
    )

    if has_repetition:
        score -= 1
        recommendations.append("Avoid repeated characters.")

    # Common and very short passwords are always weak
    if is_common or len(password) < 8:
        score = min(score, 2)

    score = max(0, min(score, 6))

    # Determine password strength and risk level
    if score <= 2:
        strength = "Weak"
        risk = "High"
    elif score <= 4:
        strength = "Moderate"
        risk = "Medium"
    else:
        strength = "Strong"
        risk = "Low"

    return score, strength, risk, recommendations


def main():
    """Run the password security assessment tool."""

    print("=" * 50)
    print("AUTOMATED PASSWORD SECURITY ASSESSMENT TOOL")
    print("Developed by Blair Sannoh")
    print("CYB333 - Security Automation")
    print("=" * 50)
    print("Use fictional passwords for testing.")
    print("Passwords are not saved by this program.")

    while True:
        password = getpass.getpass("\nEnter a test password: ")

        # Validate user input
        if not password.strip():
            print("Error: Password cannot be empty.")
            continue

        score, strength, risk, recommendations = (
            assess_password(password)
        )

        print("\n--- Assessment Results ---")
        print(f"Password Length: {len(password)}")
        print(f"Security Score: {score}/6")
        print(f"Password Strength: {strength}")
        print(f"Estimated Risk Level: {risk}")

        print("\nSecurity Recommendations:")

        if recommendations:
            for recommendation in recommendations:
                print(f"- {recommendation}")
        else:
            print("- No weaknesses detected by these checks.")

        print("- Use unique passwords for every account.")
        print("- Enable multifactor authentication.")

        choice = input(
            "\nAssess another password? (y/n): "
        ).strip().lower()

        if choice != "y":
            print("Assessment complete. Goodbye!")
            break


if __name__ == "__main__":
    main()
