menu = [
    ("Pizza", 100, False),
    ("Burger", 80, False),
    ("Sandwich", 50, True),
    ("Dosa", 60, True),
    ("Idli", 40, True),
    ("Pasta", 120, False),
    ("Tea", 20, True),
    ("Coffee", 30, True)
]

result = lambda item: item[2] == True and item[1] <= 60

veg_items = list(filter(result, menu))

print("Vegetarian Items:")

for item in veg_items:
    print(item)