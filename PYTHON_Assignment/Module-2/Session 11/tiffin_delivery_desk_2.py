import math

x = int(input("Enter x: "))
y = int(input("Enter y: "))

distance = math.sqrt(x*x + y*y)

print("Distance:", round(distance, 1), "km")

tiffins = int(input("Enter number of tiffins: "))

bags = math.ceil(tiffins / 4)

free_tiffins = math.floor(tiffins / 5)

if distance <= 5:
    delivery_charge = 0
else:
    delivery_charge = math.ceil(distance) * 10

print("Bags needed:", bags)
print("Free tiffins:", free_tiffins)
print("Delivery charge:", delivery_charge)