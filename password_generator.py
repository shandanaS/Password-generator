"""A beginner-friendly password generator using random and string."""

import random
import string


# Character sets for each password category
UPPERCASE = string.ascii_uppercase
LOWERCASE = string.ascii_lowercase
NUMBERS = string.digits
SPECIAL = string.punctuation


def display_welcome() -> None:
    """Show the program title and a short welcome message."""
    print("=" * 29)
    print("      PASSWORD GENERATOR")
    print("=" * 29)
    print()


def ask_yes_no(prompt: str) -> bool:
    """Ask a yes/no question and return True for Y, False for N."""
    while True:
        answer = input(f"{prompt} (Y/N): ").strip().upper()

        if answer in {"Y", "YES"}:
            return True
        if answer in {"N", "NO"}:
            return False

        print("Please enter Y for yes or N for no.\n")


def ask_positive_integer(prompt: str, minimum: int = 1) -> int:
    """Ask for a positive whole number and validate the input."""
    while True:
        value = input(prompt).strip()

        if not value.isdigit():
            print("Please enter a whole number.\n")
            continue

        number = int(value)
        if number < minimum:
            print(f"Please enter a number of at least {minimum}.\n")
            continue

        return number


def get_character_options() -> dict[str, bool]:
    """
    Ask which character types to include.
    Keep asking until the user selects at least one type.
    """
    while True:
        print()
        options = {
            "uppercase": ask_yes_no("Include uppercase letters?"),
            "lowercase": ask_yes_no("Include lowercase letters?"),
            "numbers": ask_yes_no("Include numbers?"),
            "special": ask_yes_no("Include special characters?"),
        }

        if any(options.values()):
            return options

        print("\nError: You must select at least one character type.")
        print("Please try again.\n")


def build_character_pools(options: dict[str, bool]) -> tuple[list[str], list[str]]:
    """
    Build the full character pool and a list of required category pools.
    Returns (all_characters, required_pools).
    """
    all_characters: list[str] = []
    required_pools: list[str] = []

    if options["uppercase"]:
        all_characters.extend(UPPERCASE)
        required_pools.append(UPPERCASE)

    if options["lowercase"]:
        all_characters.extend(LOWERCASE)
        required_pools.append(LOWERCASE)

    if options["numbers"]:
        all_characters.extend(NUMBERS)
        required_pools.append(NUMBERS)

    if options["special"]:
        all_characters.extend(SPECIAL)
        required_pools.append(SPECIAL)

    return all_characters, required_pools


def generate_password(length: int, options: dict[str, bool]) -> str:
    """
    Generate one password with at least one character from each
    selected category, then shuffle the result.
    """
    all_characters, required_pools = build_character_pools(options)

    # Start with one character from each selected category
    password_chars = [random.choice(pool) for pool in required_pools]

    # Fill the rest of the password from the full character pool
    while len(password_chars) < length:
        password_chars.append(random.choice(all_characters))

    # Shuffle so required characters are not always at the start
    random.shuffle(password_chars)
    return "".join(password_chars)


def generate_unique_password(
    length: int,
    options: dict[str, bool],
    used_passwords: set[str],
    max_attempts: int = 1000,
) -> str:
    """Generate a password that has not been used in this session."""
    for _ in range(max_attempts):
        password = generate_password(length, options)
        if password not in used_passwords:
            used_passwords.add(password)
            return password

    raise ValueError(
        "Could not create a unique password. Try a longer length or fewer passwords."
    )


def get_password_strength(length: int, options: dict[str, bool]) -> str:
    """
    Estimate password strength based on length and selected categories.
    Returns Weak, Medium, or Strong.
    """
    category_count = sum(options.values())

    # Strong: long password with several character types
    if length >= 12 and category_count >= 3:
        return "Strong"
    if length >= 16 and category_count >= 2:
        return "Strong"

    # Medium: reasonable length with multiple types
    if length >= 8 and category_count >= 2:
        return "Medium"
    if length >= 12 and category_count >= 2:
        return "Medium"

    return "Weak"


def display_password_result(password: str, strength: str) -> None:
    """Print the generated password and its strength rating."""
    print("\nGenerated Password:")
    print(password)
    print(f"\nPassword Strength: {strength}\n")


def run_generation_round(used_passwords: set[str]) -> None:
    """Collect settings from the user and generate one or more passwords."""
    print()
    length = ask_positive_integer("Enter password length: ", minimum=1)
    options = get_character_options()
    minimum_length = sum(options.values())

    while length < minimum_length:
        print(
            f"\nError: Password length must be at least {minimum_length} to "
            "include all selected character types.\n"
        )
        length = ask_positive_integer("Enter password length: ", minimum=1)

    count = ask_positive_integer(
        "How many passwords would you like to generate? ",
        minimum=1,
    )

    print()

    for index in range(count):
        try:
            password = generate_unique_password(length, options, used_passwords)
        except ValueError as error:
            print(error)
            return

        strength = get_password_strength(length, options)

        if count > 1:
            print(f"Password {index + 1}:")

        display_password_result(password, strength)


def main() -> None:
    """Run the password generator until the user chooses to exit."""
    display_welcome()

    # Track passwords generated during this session to avoid duplicates
    used_passwords: set[str] = set()

    while True:
        run_generation_round(used_passwords)

        if not ask_yes_no("Generate another password?"):
            print("\nThank you for using the Password Generator. Goodbye!")
            break


if __name__ == "__main__":
    main()
