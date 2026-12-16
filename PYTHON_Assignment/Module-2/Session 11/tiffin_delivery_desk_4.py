import math
import random

orders = [(3, 4, 10), (12, 5, 23), (0, 0, 1)]

for x, y, tiffins in orders:

    order_id = random.randint(1000, 9999)

    distance = math.sqrt(x*x + y*y)

    bags = math.ceil(tiffins / 4)

    free_tiffins = math.floor(tiffins / 5)

    if distance <= 5:
        delivery_charge = 0
    else:
        delivery_charge = math.ceil(distance) * 10

    random_value = random.random()

    if random_value < 0.2:
        discount = 50
    else:
        discount = 0

    price = (tiffins - free_tiffins) * 70

    total = price + delivery_charge - discount

    print("\n----- TIFFIN BILL -----")

    print("Order ID: TF-" + str(order_id))
    print("Distance:", round(distance, 1), "km")
    print("Bags:", bags)
    print("Free Tiffins:", free_tiffins)
    print("Delivery Charge: Rs.", delivery_charge)
    print("Discount: Rs.", discount)
    print("Total Amount: Rs.", total)