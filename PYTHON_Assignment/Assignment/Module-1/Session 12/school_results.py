students = {
    "Rahul": (85, 90, 78, 88),
    "Kiran": (76, 82, 89, 91),
    "Amit": (92, 95, 87, 90),
    "Priya": (88, 79, 85, 93),
    "Neha": (80, 84, 90, 86)
}


def get_total(marks):
    total = 0

    for mark in marks:
        total = total + mark

    return total


for name in students:
    total = get_total(students[name])
    print(name + ": " + str(total))