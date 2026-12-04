print("WELCOME TO KRISH TIFFIN SERVICE")

total_tiffins = 0
total_bill = 0

while True:

    customer_name = input("Enter Customer Name (stop to finish): ")

    if customer_name == "stop":
        break

    tiffins = int(input("Enter Number of Tiffins: "))

    print("1. Regular - Rs. 60")
    print("2. Jain - Rs. 70")
    print("3. Special - Rs. 90")

    plan = int(input("Enter Plan Number: "))

    if plan == 1:
        price = 60

    elif plan == 2:
        price = 70

    elif plan == 3:
        price = 90

    else:
        print("Invalid Plan! Order Cancelled.")
        continue

    if tiffins >= 10:
        pass  

    bill = tiffins * price

    total_tiffins = total_tiffins + tiffins
    total_bill = total_bill + bill

    print("Order received for " + customer_name)
    print("Order Bill: Rs. " + str(bill))

    if total_tiffins >= 20:
        print("Kitchen full")
        break

print("\nTOTAL ORDER SUMMARY")
print("Total Tiffins: " + str(total_tiffins))
print("Total Bill: Rs. " + str(total_bill))
print("Thank You!")