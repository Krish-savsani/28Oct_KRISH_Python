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