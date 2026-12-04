print("WELCOME TO KRISH TIFFIN SERVICE")

total_tiffins = 0

while True:

    customer_name = input("Enter Customer Name (stop to finish): ")

    if customer_name == "stop":
        break

    tiffins = int(input("Enter Number of Tiffins: "))

    total_tiffins = total_tiffins + tiffins

    print("Order received for " + customer_name)

print("Total Tiffins Ordered: " + str(total_tiffins))
print("Thank You!")