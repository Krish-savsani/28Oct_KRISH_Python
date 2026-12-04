print("Weekly Canteen Offers")

for day in range(1, 7):
    discount = 10 + (day - 1) * 5
    print("Day " + str(day) + ": Rs. " + str(discount) + " off")