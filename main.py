import hashlib
import json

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

    #pasword hash
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        print("Password successfully hashed!")
        print(password_hash)
    
    #JSON 
        try:
            with open("passwords.json", "r") as file:
                data = json.load(file)

                if not data:
                    data = {"passwords": []}

        except (FileNotFoundError, json.JSONDecodeError):
            data = {"passwords": []}

        if password_hash in data["passwords"]:
            print("This password already exists!")

        else:
            data["passwords"].append(password_hash)

            with open("passwords.json", "w") as file:
                json.dump(data, file, indent=4)

        print("Password saved successfully!")

        break

    else:
        print("Invalid password! Please try again.")
