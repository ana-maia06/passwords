
import hashlib
import json

# Main menu
while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add a new password")
    print("2. List saved passwords")
    print("3. Exit")

    choice = input("Choose an option: ")

    # Add a new password
    if choice == "1":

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

                # Hash the password
                password_hash = hashlib.sha256(password.encode()).hexdigest()

                print("Password successfully hashed!")
                print(password_hash)

                # Load existing passwords
                try:
                    with open("passwords.json", "r") as file:
                        data = json.load(file)

                        if not data:
                            data = {"passwords": []}

                except (FileNotFoundError, json.JSONDecodeError):
                    data = {"passwords": []}

                # Check if password already exists
                if password_hash in data["passwords"]:
                    print("This password already exists!")

                else:
                    data["passwords"].append(password_hash)

                    # Save passwords to JSON
                    with open("passwords.json", "w") as file:
                        json.dump(data, file, indent=4)

                    print("Password saved successfully!")

                break

            else:
                print("Invalid password! Please try again.")

    # List saved passwords
    elif choice == "2":

        try:
            with open("passwords.json", "r") as file:
                data = json.load(file)

            if data["passwords"]:
                print("\n===== SAVED PASSWORDS =====")

                for password_hash in data["passwords"]:
                    print(password_hash)

            else:
                print("No passwords saved yet!")

        except (FileNotFoundError, json.JSONDecodeError):
            print("No passwords saved yet!")

    # Exit program
    elif choice == "3":
        print("Goodbye!")
        break

    # Invalid menu option
    else:
        print("Invalid option. Please try again.")
