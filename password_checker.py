
import secrets
import string


def analyze_password(password):

    score = 0
    suggestions = []

    # Common passwords
    common_passwords = [
        "password", "123456", "qwerty", "admin",
        "welcome", "abc123", "letmein", "iloveyou"
    ]

    is_common = password.lower() in common_passwords

    # Repeated character check
    has_repeated_chars = False

    for i in range(len(password) - 3):
        if (password[i] == password[i+1] ==
                password[i+2] == password[i+3]):
            has_repeated_chars = True
            break

    # Predictable pattern check
    predictable_patterns = [
        "1234", "2345", "3456", "4567",
        "abcd", "bcde", "qwerty", "asdf"
    ]

    has_predictable_pattern = any(
        pattern in password.lower()
        for pattern in predictable_patterns
    )

    # Password length
    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    # Uppercase check
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Lowercase check
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Number check
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Special character check
    if any(not char.isalnum() for char in password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    # Additional warnings
    if is_common:
        suggestions.append("Avoid commonly used passwords.")

    if has_repeated_chars:
        suggestions.append("Avoid repeating the same character many times.")

    if has_predictable_pattern:
        suggestions.append("Avoid predictable sequences like 1234 or abcd.")

    # Determine password strength
    if is_common or has_repeated_chars or has_predictable_pattern:
        strength = "WEAK"
    elif score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    # Check whether all current checks are passed
    passed_all_checks = (
        score == 5
        and not is_common
        and not has_repeated_chars
        and not has_predictable_pattern
    )

    if passed_all_checks:
        suggestions.append("Your password passes all our current checks!")

    # Return results to Flask
    return {
        "score": score,
        "strength": strength,
        "suggestions": suggestions,
        "is_common": is_common,
        "has_repeated_chars": has_repeated_chars,
        "has_predictable_pattern": has_predictable_pattern
    }


# Secure Password Generator
def generate_secure_password():

    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    numbers = string.digits
    special = string.punctuation

    password_chars = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(numbers),
        secrets.choice(special)
    ]

    all_characters = uppercase + lowercase + numbers + special

    for i in range(12):
        password_chars.append(secrets.choice(all_characters))

    secrets.SystemRandom().shuffle(password_chars)

    generated_password = "".join(password_chars)

    return generated_password
