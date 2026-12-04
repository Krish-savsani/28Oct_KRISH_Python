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


def get_grade(percentage):

    if percentage >= 75:
        return "A"

    elif percentage >= 60:
        return "B"

    elif percentage >= 40:
        return "C"

    else:
        return "F"


def get_result(marks):

    total = get_total(marks)

    percentage = total / 400 * 100

    grade = get_grade(percentage)

    return total, percentage, grade


for name in students:

    total, percentage, grade = get_result(students[name])

    print(
        name + ": Total = " + str(total)
        + ", Percentage = " + str(percentage)
        + "%, Grade = " + grade
    )