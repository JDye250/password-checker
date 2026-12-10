import getpass
weak_passwords = ["password123!", "1233456789101112","password789!"]
print("Welcome to password checker!")
password = getpass.getpass('Please enter your password to check its strength: ')
score = 0
print("Checking password strength...")
print("Is your password at least 12 characters long?")
if len(password) >= 12:
    print("Yes, your password is at least 12 characters long.")
    score += 1
else:
    print("No, make sure your password is at least 12 characters long.")
print("Does your password contain an uppercase letter?")
if any(char.isupper() for char in password):
    print("Yes, your password contains an uppercase letter.")
    score += 1
else:
    print("No, make sure your password contains an uppercase letter.")
print("Does your password contain a lowercase letter?")
if any(char.islower() for char in password):
    print("Yes, your password contains a lowercase letter.")
    score += 1
else:
    print("No, make sure your password contains a lowercase letter.")
print("Does your password contain a digit?")
if any(char.isdigit() for char in password):
    print("Yes, your password contains a digit.")
    score += 1
else:
    print("No, make sure your password contains a digit.")
print("Does your password contain a special character?")
if any(not char.isalnum() for char in password):
    print("Yes, your password contains a special character.")
    score += 1
else:
    print("No, make sure your password contains a special character.")
print("Is your password not a common weak password?")
if password.lower() not in weak_passwords:
    print("Yes, your password is not a common weak password.")
    score += 1
else:
    print("No, your password is a common weak password. Please choose a stronger password.")
print("Your password strength score is: ", score, "/ 6")
if password.lower() in weak_passwords:
    print("Rating: Weak")
elif score >= 5:
    print("Rating: Strong")
elif score >= 4:
    print("Rating: Moderate")
else:
    print("Rating: Weak")