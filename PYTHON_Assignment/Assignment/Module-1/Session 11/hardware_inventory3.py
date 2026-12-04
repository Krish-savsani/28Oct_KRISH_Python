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

print("Hardware Shop Inventory")
print("------------------------------")

for item, units in stock.items():
    print(item, "\t", units)

while True:
    print("\n----- MENU -----")
    print("1. Sale")
    print("2. Restock")
    print("3. Exit")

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
        print("Thank you for visiting!")
        break

    else:
        print("Invalid choice")