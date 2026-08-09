import math
import secrets
import string


MIN_LENGTH = 15
MAX_LENGTH = 64


def get_password_length():
    while True:
        try:
            length = int(input(f"Enter password length ({MIN_LENGTH}-{MAX_LENGTH}): "))

            if MIN_LENGTH <= length <= MAX_LENGTH:
                return length

            print(f"Please enter a length between {MIN_LENGTH} and {MAX_LENGTH}.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_choice(message):
    while True:
        choice = input(f"{message} [Y/n]: ").strip().lower()

        if choice in ("y", "yes", ""):
            return True

        if choice in ("n", "no"):
            return False

        print("Please enter Y or N.")


def build_character_pool(include_uppercase,
                         include_lowercase,
                         include_digits,
                         include_special):
    pool = ""

    if include_uppercase:
        pool += string.ascii_uppercase

    if include_lowercase:
        pool += string.ascii_lowercase

    if include_digits:
        pool += string.digits

    if include_special:
        pool += string.punctuation

    return pool


def generate_password(
    length,
    include_uppercase,
    include_lowercase,
    include_digits,
    include_special
):
    character_sets = []

    if include_uppercase:
        character_sets.append(string.ascii_uppercase)

    if include_lowercase:
        character_sets.append(string.ascii_lowercase)

    if include_digits:
        character_sets.append(string.digits)

    if include_special:
        character_sets.append(string.punctuation)

    password_characters = []

    # Guarantee at least one character from every selected category
    for character_set in character_sets:
        password_characters.append(secrets.choice(character_set))

    # Combined pool for remaining characters
    character_pool = "".join(character_sets)

    # Fill the remaining positions
    for _ in range(length - len(password_characters)):
        password_characters.append(secrets.choice(character_pool))

    # Securely shuffle the generated characters
    secrets.SystemRandom().shuffle(password_characters)

    return "".join(password_characters)


def calculate_entropy(length, character_pool_size):
    return length * math.log2(character_pool_size)


def get_security_level(entropy):
    if entropy >= 100:
        return "Very Strong"
    elif entropy >= 80:
        return "Strong"
    elif entropy >= 60:
        return "Moderate"
    else:
        return "Weak"


def main():
    print("=" * 50)
    print("           SECURE PASSWORD GENERATOR")
    print("=" * 50)

    length = get_password_length()

    include_uppercase = get_choice("Include uppercase letters?")
    include_lowercase = get_choice("Include lowercase letters?")
    include_digits = get_choice("Include numbers?")
    include_special = get_choice("Include special characters?")

    character_pool = build_character_pool(
        include_uppercase,
        include_lowercase,
        include_digits,
        include_special
    )

    if not character_pool:
        print("\nError: At least one character type must be selected.")
        return

    password = generate_password(
        length,
        include_uppercase,
        include_lowercase,
        include_digits,
        include_special
    )

    entropy = calculate_entropy(
        length,
        len(character_pool)
    )

    security_level = get_security_level(entropy)

    print("\nGenerating secure password...")
    print("\n" + "=" * 50)
    print("                RESULT")
    print("=" * 50)

    print(f"Password       : {password}")
    print(f"Length         : {length}")
    print(f"Character pool : {len(character_pool)} characters")
    print(f"Entropy        : {entropy:.2f} bits")
    print(f"Security level : {security_level}")

    print("=" * 50)


if __name__ == "__main__":
    main()