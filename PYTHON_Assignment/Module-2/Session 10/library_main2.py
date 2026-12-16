from library_utils_2 import issue_book, books_of

register = []

issue_book(register, "Rahul", "Python", 1)
issue_book(register, "Rahul", "Java", 2)
issue_book(register, "Amit", "HTML", 3)
issue_book(register, "Amit", "CSS", 4)
issue_book(register, "Priya", "C Language", 5)

print("Rahul:",books_of(register,"Rahul"))
print("Amit:",books_of(register,"Amit"))
print("Priya:",books_of(register,"Priya"))