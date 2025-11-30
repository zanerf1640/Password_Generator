import string
import random

def generate_password(length, include_uppercase, include_numbers, include_special):
    # Define character sets
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

    # Collect required character sets
    required_sets = [lower]
    if include_uppercase:
        required_sets.append(upper)
    if include_numbers:
        required_sets.append(digits)
    if include_special:
        required_sets.append(special)

    # Checking if lenth is long enough
    if length < len(required_sets):
        raise ValueError(f"Password length must be at least {len(required_sets)} to include all selected character types.")

    # Making sure there is atleast one character from each required set
    password_chars = [random.choice(char_set) for char_set in required_sets]

    # Filling the rest of the password with random choices from all selected sets
    all_characters = ''.join(required_sets)
    password_chars += [random.choice(all_characters) for _ in range(length - len(password_chars))]

    # Shuffle to avoid predictable positions
    random.shuffle(password_chars)
    return ''.join(password_chars)

def main():
    try:
        length = int(input('Enter password length: '))
        include_uppercase = input('Include uppercase letters? (y/n): ').lower() == 'y'
        include_numbers = input('Include numbers? (y/n): ').lower() == 'y'
        include_special = input('Include special characters? (y/n): ').lower() == 'y'

        password = generate_password(length, include_uppercase, include_numbers, include_special)
        print(password)
    except ValueError as ve:
        print(f"Error: {ve}")

if __name__ == '__main__':
    main()