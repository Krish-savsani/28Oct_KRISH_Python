import random

order_id = random.randint(1000, 9999)

print("Order ID: TF-" + str(order_id))

lucky = random.random()

print("Random Value:", round(lucky, 2))

if lucky < 0.2:
    print("Discount Applied: Rs.50")
else:
    print("No Discount")