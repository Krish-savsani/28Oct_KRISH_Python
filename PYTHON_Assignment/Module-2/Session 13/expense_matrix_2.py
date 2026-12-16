expenses = [
    [5000, 2000, 6000, 1500],
    [6000, 2500, 6500, 2000],
    [5500, 1800, 7000, 2500],
    [7000, 2200, 7500, 1800],
    [6500, 2000, 8000, 2200],
    [7500, 2500, 8500, 3000]
]

categories = ["Food", "Transport", "Rent Share", "Entertainment"]

by_category = [
    [row[c] for row in expenses]
    for c in range(4)
]

for i in range(4):
    print(categories[i], ":", sum(by_category[i]))