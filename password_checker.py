import re

def check_password_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1
    else:
        print(" Password should be at least 8 characters")

    if re.search("[A-Z]", password):
        score += 1
    else:
        print(" Add at least one uppercase letter")

    if re.search("[a-z]", password):
        score += 1
    else:
        print("❌ Add at least one lowercase letter")

    if re.search("[0-9]", password):
        score += 1
    else:
        print(" Add at least one number")

    if re.search("[@#$%^&*!]", password):
        score += 1
    else:
        print("Add a special character")

    print("\nPassword Score:", score, "/5")

    if score <= 2:
        print(" Password Strength: Weak")

    elif score <= 4:
        print(" Password Strength: Medium")

    else:
        print(" Password Strength: Strong")


password = input("Enter your password: ")
check_password_strength(password)
