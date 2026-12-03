import hashlib

while True:
    password = input("Please enter your password: ")

    # Check password length
    has_valid_length = len(password) >= 8

    # Initialize validation variables
    has_uppercase = False
    has_lowercase = False
    has_digit = False
    has_special = False

    # Check each character
    for character in password:
        if character.isupper():
            has_uppercase = True

        if character.islower():
            has_lowercase = True

        if character.isdigit():
            has_digit = True

        if character in "!@#$%^&*":
            has_special = True

    # Check all requirements
    if (has_valid_length and has_uppercase and
        has_lowercase and has_digit and has_special):

        print("Password is valid!")
        break

    else:
        print("Invalid password! Please try again.")
