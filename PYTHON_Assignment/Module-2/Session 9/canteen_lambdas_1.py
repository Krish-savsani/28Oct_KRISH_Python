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

result = lambda item: (
    item[0].upper(),
    round(item[1] * 1.05, 2)
)

new_menu = list(map(result, menu))

print(new_menu)