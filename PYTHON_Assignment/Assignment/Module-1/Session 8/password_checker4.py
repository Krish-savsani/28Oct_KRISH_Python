password = input("Enter Password: ")

print("Password Length:", len(password))
print("First Character:", password[0])
print("Last Character:", password[-1])
print("Reversed Password:", password[::-1])

digits = 0
uppercase = 0
lowercase = 0
special = 0

for letter in password:

    if letter.isdigit():
        digits = digits + 1

    elif letter.isupper():
        uppercase = uppercase + 1

    elif letter.islower():
        lowercase = lowercase + 1

    else:
        special = special + 1

print("Digits:", digits)
print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Special Characters:", special)

# Password Strength

if len(password) >= 8 and digits >= 1 and uppercase >= 1 and lowercase >= 1 and special >= 1:
    strength = "Strong"

elif len(password) >= 6 and digits >= 1 and (uppercase >= 1 or lowercase >= 1):
    strength = "Medium"

else:
    strength = "Weak"

print("Password Strength:", strength)

# Masked Password

masked_password = password[:2] + "*" * (len(password) - 4) + password[-2:]

print("Masked Password:", masked_password)