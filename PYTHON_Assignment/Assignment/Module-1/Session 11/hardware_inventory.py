stock = {
    "Hammer": 25,
    "Screwdriver": 40,
    "Drill Machine": 12,
    "Pliers": 30,
    "Wrench": 18,
    "Measuring Tape": 50
}

print("Hardware Shop Inventory")
print("------------------------------")

for item, units in stock.items():
    print(item, "\t", units)