customer_name = input("Enter Customer Name: ")
item_name = input("Enter Item Name: ")

quantity = int(input("Enter Quantity: "))
price = float(input("Enter Price Per Unit: "))

amount = quantity * price
gst = amount * 5 / 100
final_total = amount + gst
whole_total = int(final_total)

print("\n\"KRISH KIRANA STORE\"")

print("\nCustomer Details:")
print("Customer: " + customer_name)
print("Item: " + item_name)
print("Quantity: " + str(quantity))

print("\nBill Amount:")
print("Item Amount: " + str(amount))
print("GST (5%): " + str(gst))
print("Final Total: " + str(final_total))
print("Whole Rupees: " + str(whole_total))