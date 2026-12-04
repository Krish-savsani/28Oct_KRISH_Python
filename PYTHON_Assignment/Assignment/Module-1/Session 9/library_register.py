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
    print("3. Exit")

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
            print("Sorry! Book is not available on shelf.")

    elif choice == "3":

        print("Thank you for visiting the library!")
        break

    else:
        print("Invalid choice! Please try again.")