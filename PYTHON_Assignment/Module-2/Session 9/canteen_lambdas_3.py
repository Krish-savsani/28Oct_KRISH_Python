from functools import reduce

def order_total(prices):

    total = reduce(lambda a, b: a + b, prices)

    final_total = (lambda x: x - 15 if x > 200 else x)(total)

    return final_total


print("Order 1:", order_total([100, 80]))
print("Order 2:", order_total([100, 100]))
print("Order 3:", order_total([100, 100, 60]))