def gst_amount(price, rate=18):
    return price * rate / 100

def cart_total(inventory, cart):
    total = 0

    for name, qty in cart.items():
        if name in inventory:
            total+=inventory[name]['price'] * qty
        else:
            print("not found in inventory",name)

    total=total+gst_amount(total)

    total=round(total, 2)

    print("Total with GST:", total)

    return total
