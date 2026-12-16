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
record_payment(register, "C", "301", "January", 1000)