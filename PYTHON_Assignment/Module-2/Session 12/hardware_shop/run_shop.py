from hardware_shop import stock

inventory = {}

stock.add_item(inventory, "Plywood", 3, 1200)
stock.add_item(inventory, "Fevicol", 8, 250)
stock.add_item(inventory, "Screws", 4, 100)
stock.add_item(inventory, "Paint", 10, 450)
stock.add_item(inventory, "Hinges", 5, 75)
stock.add_item(inventory, "Handles", 2, 180)

print("Low Stock Items:", stock.low_stock(inventory))