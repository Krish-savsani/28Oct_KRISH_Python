import library_utils3 as lib

register = []

while True:
    print("\n1. Issue Book")
    print("2. Return Book")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        member = input("Enter member name: ")
        title = input("Enter book name: ")
        issue_day = int(input("Enter issue day: "))

        lib.issue_book(register, member, title, issue_day)

        print("Book Issued Successfully!")

    elif choice == "2":
        member = input("Enter member name: ")
        issue_day = int(input("Enter issue day: "))
        return_day = int(input("Enter return day: "))

        late = lib.days_late(issue_day, return_day)
        fine = lib.fine_amount(late)

        print("Late Days:", late)
        print("Fine Amount:", fine)

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")