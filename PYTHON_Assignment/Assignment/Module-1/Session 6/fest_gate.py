print("WELCOME TO COLLEGE FEST")

count = 0

name = input("Enter Visitor Name (type done to stop): ")

while name != "done":

    count = count + 1

    print("Welcome " + name)

    name = input("Enter Visitor Name (type done to stop): ")

print("Total Visitors Entered: " + str(count))
print("Thank You!")