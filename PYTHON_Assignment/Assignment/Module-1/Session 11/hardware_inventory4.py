stock = {
    "Hammer": 25,
    "Screwdriver": 40,
    "Drill Machine": 12,
    "Pliers": 30,
    "Wrench": 18,
    "Measuring Tape": 50
}

prices = {
    "Hammer": 150,
    "Screwdriver": 100,
    "Drill Machine": 2500,
    "Pliers": 200,
    "Wrench": 180,
    "Measuring Tape": 120
}

while True:
    print("\n----- HARDWARE SHOP MENU -----")
    print("1. Sale")
    print("2. Restock")
    print("3. Report")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item name: ")
        quantity = int(input("Enter quantity: "))

        if item in stock:
            if quantity > 0 and stock[item] >= quantity:
                stock[item] = stock[item] - quantity

                total = prices[item] * quantity

                print("\n----- BILL -----")
                print("Item:", item)
                print("Quantity:", quantity)
                print("Price per unit: ₹", prices[item])
                print("Total Amount: ₹", total)
                print("Remaining Stock:", stock[item])
            else:
                print("Not enough stock")
        else:
            print("Not available")

    elif choice == "2":
        item = input("Enter item name: ")
        units = int(input("Enter units to restock: "))

        if units > 0:
            if item in stock:
                stock[item] = stock[item] + units
            else:
                price = int(input("Enter price per unit: ₹"))
                stock[item] = units
                prices[item] = price

            print("Restock successful!")
            print("Item:", item)
            print("Updated Units:", stock[item])
        else:
            print("Enter valid units")

    elif choice == "3":
        print("\n----- INVENTORY REPORT -----")

        print("\nItems with fewer than 10 units:")
        for item, units in stock.items():
            if units < 10:
                print(item, "-", units)

        total_units = sum(stock.values())
        print("\nTotal Units:", total_units)

        print("\nAll Item Names:")
        print(" ".join(stock.keys()))

    elif choice == "4":
        print("Thank you for visiting!")
        break

    else:
        print("Invalid choice")