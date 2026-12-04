shelf = [
    "Python Basics",
    "Learn HTML",
    "CSS Mastery",
    "JavaScript Guide",
    "Data Science",
    "AI for Beginners",
    "Web Development",
    "Python Projects"
]

while True:

    print("\n===== LIBRARY MENU =====")
    print("1. Show Shelf")
    print("2. Issue a Book")
    print("3. Add Book")
    print("4. Remove Last Title")
    print("5. Sort Shelf")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\nAvailable Books:")

        for book in shelf:
            print(book)

    elif choice == "2":

        title = input("Enter book title to issue: ")

        if title in shelf:
            shelf.remove(title)
            print("Book issued successfully!")
        else:
            print("Book is not available on shelf.")

    elif choice == "3":

        title = input("Enter new book title: ")
        position = int(input("Enter position (0 for top): "))

        if position == 0:
            shelf.insert(0, title)
            print("Book added at the top!")
        else:
            shelf.append(title)
            print("Book added at the end!")

        print("\nUpdated Shelf:")

        for book in shelf:
            print(book)

    elif choice == "4":

        if len(shelf) > 0:
            removed_book = shelf.pop()
            print("Removed Book: " + removed_book)
        else:
            print("Shelf is empty")

    elif choice == "5":

        print("\nBooks Z to A:")

        for book in sorted(shelf, reverse=True):
            print(book)

        shelf.sort()

        print("\nBooks A to Z:")

        for book in shelf:
            print(book)

    elif choice == "6":

        print("Thank you for visiting the library!")
        break

    else:
        print("Invalid choice! Please try again.")