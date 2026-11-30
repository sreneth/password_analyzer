"""Educational password strength analyzer. Uses only the Python standard library."""
import secrets
import string


def analyze_password(password: str) -> dict:
    """Return a strength score, rating, and feedback for a password."""
    if not password:
        return {
            "score": 0,
            "rating": "Very weak",
            "checks": {},
            "suggestions": ["Enter a password to analyze."],
        }

    checks = {
        "At least 12 characters": len(password) >= 12,
        "At least 16 characters (recommended)": len(password) >= 16,
        "Contains lowercase letters": any(c.islower() for c in password),
        "Contains uppercase letters": any(c.isupper() for c in password),
        "Contains numbers": any(c.isdigit() for c in password),
        "Contains symbols": any(not c.isalnum() and not c.isspace() for c in password),
        "No whitespace": not any(c.isspace() for c in password),
        "No repeated character run of 3 or more": not has_long_repeat(password),
    }

    # Score core properties; the 16-character check is an additional bonus.
    core = [
        checks["At least 12 characters"],
        checks["Contains lowercase letters"],
        checks["Contains uppercase letters"],
        checks["Contains numbers"],
        checks["Contains symbols"],
        checks["No whitespace"],
        checks["No repeated character run of 3 or more"],
    ]
    score = sum(core) + int(checks["At least 16 characters (recommended)"])

    if score <= 2:
        rating = "Very weak"
    elif score <= 4:
        rating = "Weak"
    elif score <= 6:
        rating = "Good"
    else:
        rating = "Strong"

    suggestions = []
    if len(password) < 12:
        suggestions.append("Use at least 12 characters; 16 or more is better.")
    if not checks["Contains lowercase letters"]:
        suggestions.append("Add lowercase letters.")
    if not checks["Contains uppercase letters"]:
        suggestions.append("Add uppercase letters.")
    if not checks["Contains numbers"]:
        suggestions.append("Add numbers.")
    if not checks["Contains symbols"]:
        suggestions.append("Add symbols, if the website allows them.")
    if not checks["No whitespace"]:
        suggestions.append("Remove spaces if the target service does not allow them.")
    if not checks["No repeated character run of 3 or more"]:
        suggestions.append("Avoid long runs such as 'aaa' or '111'.")
    if len(set(password)) < max(5, len(password) // 3):
        suggestions.append("Use a more varied mix of characters; avoid repeated patterns.")
    if not suggestions:
        suggestions.append("Looks stronger against these basic checks. Use a unique password for every account.")

    return {
        "score": score,
        "rating": rating,
        "checks": checks,
        "suggestions": suggestions,
    }


def has_long_repeat(value: str) -> bool:
    """True if the same character occurs 3 or more times consecutively."""
    run = 1
    for i in range(1, len(value)):
        run = run + 1 if value[i] == value[i - 1] else 1
        if run >= 3:
            return True
    return False


def generate_password(length: int = 18) -> str:
    """Generate a random password containing all four character groups."""
    if length < 12:
        raise ValueError("Generated passwords must be at least 12 characters.")

    groups = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        "!@#$%^&*()-_=+",
    ]
    chars = [secrets.choice(group) for group in groups]
    alphabet = "".join(groups)
    chars.extend(secrets.choice(alphabet) for _ in range(length - len(chars)))

    # Securely shuffle the selected characters.
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]
    return "".join(chars)


def main():
    print("=== Password Strength Analyzer ===")
    password = input("Enter a password to check (input is not saved): ")
    result = analyze_password(password)

    print(f"\nStrength: {result['rating']} ({result['score']}/8)")
    print("\nChecks:")
    for label, passed in result["checks"].items():
        print(f"  [{'✓' if passed else ' '}] {label}")

    print("\nSuggestions:")
    for item in result["suggestions"]:
        print(f"  - {item}")

    print("\nSuggested stronger alternative:")
    print(f"  {generate_password()}")


if __name__ == "__main__":
    main()
