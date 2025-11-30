import string
import random


def generate_password(length, include_uppercase, include_numbers, include_special):
    # Define character sets
    characters = string.ascii_lowercase
    #gneral idea
    if include_uppercase:
        characters += string.ascii_uppercase
    
    if include_numbers:
        characters += string.digits

    if include_special:
        characters += string.punctuation

    while True:
        password = ''.join(random.choice(characters) for _ in range(length))
        if validate_password(password, include_uppercase, include_numbers, include_special):
            return password
    


def validate_password(password, include_uppercase, include_numbers, include_special):
    if include_uppercase and not any(char.isupper() for char in password):
        return False
    if include_numbers and not any(char.isdigit() for char in password):
        return False
    if include_special and not any(char in string.punctuation for char in password):
        return False
    return True


def main():
    length = int(input('Enter password length: '))
    #Use format to convert to lower to make sure you always remember (yes/no)
    include_uppercase = input(
        'Include uppercase letters? (y/n): ').lower() == 'y'
    
    include_numbers = input(
        'Include numbers? (y/n): ').lower() == 'y'
    
    include_special = input(
        'Include special characters? (y/n): ').lower() == 'y'
    
    password = generate_password(
        length, include_uppercase, include_numbers, include_special)
    #make sure to output includes all values based on inputs
    

    print(password)

if __name__ == '__main__':
    main()