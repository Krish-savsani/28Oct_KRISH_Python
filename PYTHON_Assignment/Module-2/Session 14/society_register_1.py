def add_flat(register, wing, flat, owner, due):

    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        "owner": owner,
        "due": due
    }

register = {}

while True:
    wing = input("Enter wing (or done): ")

    if wing.lower() == "done":
        break

    flat = input("Enter flat number: ")
    owner = input("Enter owner name: ")
    due = int(input("Enter due amount: "))

    add_flat(register, wing, flat, owner, due)

print("\nSociety Register:")

for wing, flats in register.items():
    print(wing, ":", flats)