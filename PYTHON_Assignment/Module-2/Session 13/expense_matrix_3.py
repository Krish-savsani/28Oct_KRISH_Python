expenses = [
    [5000, 2000, 6000, 1500],
    [6000, 2500, 6500, 2000],
    [5500, 1800, 7000, 2500],
    [7000, 2200, 7500, 1800],
    [6500, 2000, 8000, 2200],
    [7500, 2500, 8500, 3000]
]

months=["January","February","March","April","May","June"]

categories = ["Food", "Transport", "Rent Share", "Entertainment"]

big_expenses = [
    (months[i], categories[j], expenses[i][j])
    for i in range(6)
    for j in range(4)
    if expenses[i][j] > 5000
]

for item in big_expenses:
    print(item)