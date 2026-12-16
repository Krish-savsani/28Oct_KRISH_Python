def add_flat(register, wing, flat, owner, due):

    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        "owner": owner,
        "due": due
    }

def record_payment(register, wing, flat, month, amount):

    if wing in register and flat in register[wing]:

        details = register[wing][flat]

        if "payments" not in details:
            details["payments"] = {}

        details["payments"][month] = amount

    else:
        print("Flat not found")


register = {}

add_flat(register, "A", "101", "Rahul", 5000)
add_flat(register, "A", "102", "Amit", 4000)
add_flat(register, "A", "103", "Priya", 6000)
add_flat(register, "B", "201", "Raj", 7000)
add_flat(register, "B", "202", "Neha", 3000)
add_flat(register, "B", "203", "Karan", 8000)

record_payment(register, "A", "101", "January", 2000)
record_payment(register, "A", "101", "February", 1000)
record_payment(register, "A", "102", "January", 1500)
record_payment(register, "A", "103", "January", 3000)
record_payment(register, "B", "201", "January", 2000)

total_due = 0
total_paid = 0

print("\n----- SOCIETY REPORT -----")

for wing, flats in register.items():

    print("\nWing:", wing)

    for flat, details in flats.items():

        due = details["due"]
        paid = sum(details.get("payments", {}).values())

        outstanding = due - paid

        total_due += due
        total_paid += paid

        print("Flat:", flat)
        print("Owner:", details["owner"])
        print("Due:", due)
        print("Paid:", paid)
        print("Outstanding:", outstanding)

print("\n----- TOTAL REPORT -----")

print("Total Due:", total_due)
print("Total Paid:", total_paid)
print("Total Outstanding:", total_due - total_paid)