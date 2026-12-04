rows = int(input("Enter number of rows (1 to 8): "))

if rows < 1 or rows > 8:
    print("Invalid rows! Enter between 1 and 8.")

else:

    print("\nRight Angled Star Triangle")

    i = 1

    while i <= rows:
        j = 1

        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i + 1

    print("\nInverted Star Triangle")

    i = rows

    while i >= 1:
        j = 1

        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i - 1