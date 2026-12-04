dishes = [
    "Veg Sandwich",
    "Masala Dosa",
    "Pav Bhaji",
    "Paneer Pizza",
    "Veg Burger",
    "Manchurian",
    "Chole Bhature",
    "French Fries"
]

prices = [40, 70, 80, 120, 90, 55, 100, 50]

count = 0

for dish in dishes:
    count = count + 1
    print(str(count) + ". " + dish)

total = 0
costly_count = 0

for price in prices:
    total = total + price

    if price > 60:
        costly_count = costly_count + 1

print("Total Price: " + str(total))
print("Dishes above 60: " + str(costly_count))

print("\nWeekly Canteen Offers")

for day in range(1, 7):
    discount = 10 + (day - 1) * 5
    print("Day " + str(day) + ": Rs. " + str(discount) + " off")

board_name = "HARIVANDANA COLLEGE CANTEEN"

vowels = 0
spaces = 0

for letter in board_name:

    if letter in "aeiouAEIOU":
        vowels = vowels + 1

    if letter == " ":
        spaces = spaces + 1

print("\nCanteen Board: " + board_name)
print("Total Vowels: " + str(vowels))
print("Total Spaces: " + str(spaces))