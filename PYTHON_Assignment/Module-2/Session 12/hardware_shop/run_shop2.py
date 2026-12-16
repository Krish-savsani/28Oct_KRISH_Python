from hardware_shop import stock, pricing

inventory = {}

stock.add_item(inventory, "Plywood", 10, 1200)
stock.add_item(inventory, "Fevicol", 8, 250)
stock.add_item(inventory, "Screws", 20, 100)

cart = {
    "Plywood": 1,
    "Fevicol": 2,
    "Screws": 3
}

pricing.cart_total(inventory, cart)
