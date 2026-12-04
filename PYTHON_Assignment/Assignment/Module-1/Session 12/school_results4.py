from functools import reduce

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

    print(name + ": Total = " + str(total)
          + ", Percentage = " + str(percentage)
          + "%, Grade = " + grade)

student_name = "Rahul"
marks = students[student_name]

grace_marks = list(map(
    lambda mark: min(mark + 5, 100), marks
))

print("Student:", student_name)
print("Original Marks:", marks)
print("Grace Marks:", grace_marks)

failed_marks = list(filter(
    lambda mark: mark < 40, marks
))

print("Marks Below 40:", failed_marks)

totals = []

for name in students:
    totals.append(get_total(students[name]))

print("All Totals:", totals)

highest_total = reduce(
    lambda a, b: a if a > b else b,
    totals
)

for name in students:
    if get_total(students[name]) == highest_total:
        topper_name = name

print("Highest Total:", highest_total)
print("Topper Name:", topper_name)