dishes = [
    "Veg Sandwich",
    "Masala Dosa",
    "Pav Bhaji",
    "Paneer Pizza",
    "Veg Burger",
    "Manchurian",
    "Chole Bhature",
    "French Fries"
]

prices = [40, 70, 80, 120, 90, 55, 100, 50]

count = 0

for dish in dishes:
    count = count + 1
    print(str(count) + ". " + dish)

total = 0
costly_count = 0

for price in prices:
    total = total + price

    if price > 60:
        costly_count = costly_count + 1

print("Total Price: " + str(total))
print("Dishes above 60: " + str(costly_count))