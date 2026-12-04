# Map and Filter using Lambda

student_name = "Rahul"

marks = students[student_name]

grace_marks = list(map(lambda mark: min(mark + 5, 100), marks))

print("Student:", student_name)
print("Original Marks:", marks)
print("Grace Marks:", grace_marks)

failed_marks = list(filter(lambda mark: mark < 40, marks))

print("Marks Below 40:", failed_marks)