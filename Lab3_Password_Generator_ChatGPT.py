import string
import random

def generate_password(length, include_uppercase, include_numbers, include_special):
    # Start with lowercase letters
    characters = string.ascii_lowercase

    # Add character sets based on user choices
    if include_uppercase:
        characters += string.ascii_uppercase
    if include_numbers:
        characters += string.digits
    if include_special:
        characters += string.punctuation

    # Ensure there is at least one character set
    if not characters:
        return "Error: No character set selected."

    # Generate the password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def main():
    length = int(input("Enter password length: "))

    include_uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
    include_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    include_special = input("Include special characters? (y/n): ").lower() == 'y'

    password = generate_password(length, include_uppercase, include_numbers, include_special)

    print("\nGenerated password:", password)


if __name__ == '__main__':
    main()
