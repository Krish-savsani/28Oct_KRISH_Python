expenses = [
    [5000, 2000, 6000, 1500],
    [6000, 2500, 6500, 2000],
    [5500, 1800, 7000, 2500],
    [7000, 2200, 7500, 1800],
    [6500, 2000, 8000, 2200],
    [7500, 2500, 8500, 3000]
]

months=["January","February","March","April","May","June"]

month_totals = [sum(row) for row in expenses]

for i in range(len(months)):
    print(months[i], ":", month_totals[i])