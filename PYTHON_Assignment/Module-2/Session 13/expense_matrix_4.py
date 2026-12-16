expenses = [
    [5000, 2000, 6000, 1500],
    [6000, 2500, 6500, 2000],
    [5500, 1800, 7000, 2500],
    [7000, 2200, 7500, 1800],
    [6500, 2000, 8000, 2200],
    [7500, 2500, 8500, 3000]
]

months=["January","February","March","April","May","June"]

savings_plan = [
    [
        round(row[c] * 0.9) if c in [1, 3] else row[c]
        for c in range(4)
    ]
    for row in expenses
]

old_total = [sum(row) for row in expenses]

new_total = [sum(row) for row in savings_plan]

for i in range(6):
    print(months[i])
    print("Old Total:", old_total[i])
    print("New Total:", new_total[i])