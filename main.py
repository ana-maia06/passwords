password = input("Please enter your password: ")

#check password length
if len(password) >= 8:
    print("Password length is valid!")
else:
    print("Error: Password must contain at least 8 characters.")

#check for uppercase letters in pqssword
has_uppercase = False

for character in password:
    if character.isupper():
        has_uppercase = True

if has_uppercase:
    print("Password contains an uppercase letter!")
else:
    print("Error: Password must contain at least one uppercase letter.")

#check for lowercase letter in password
has_lowercase = False

for character in password:
    if character.islower():
        has_lowercase = True

if has_lowercase:
    print("Password contains a lowercase letter!")
else:
    print("Error: Password must contain at least ine lowercase letter.")

#check for digit in password
has_digit = False

for character in password:
    if character.isdigit():
        has_digit = True

if has_digit:
    print("Password contains at least one digit!")
else:
    print("Error: Password must contain at least one digit.")

#check for special character in password
has_special = False

for character in password:
    if character in "!@#$%^&*":
        has_special = True

if has_special: 
    print("Password contains at least one special character!")
else:
    print("Error: Password must contain at least one special character.")


