# Added by Steve Sekapin - 10/24/2025
# Enhancement: Minimum password length validation (8 characters)

def check_password_strength(password):
    if not password:
        return False

    # ✅ New rule: must have at least 8 characters
    if len(password) < 8:
        return False

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(not c.isalnum() for c in password)

    return has_upper and has_lower and has_digit and has_symbol
