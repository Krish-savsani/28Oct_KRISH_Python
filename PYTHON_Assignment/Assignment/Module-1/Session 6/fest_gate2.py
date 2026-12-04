print("WELCOME TO COLLEGE FEST")

secret_code = "KRISH"
attempts = 0
unlocked = False

while attempts < 3 and unlocked == False:

    code = input("Enter Volunteer Code: ")
    attempts = attempts + 1

    if code == secret_code:
        unlocked = True
    else:
        print("Wrong Code! Try Again.")

if unlocked == True:
    print("Gate unlocked")

    count = 0

    name = input("Enter Visitor Name (type done to stop): ")

    while name != "done":

        count = count + 1
        print("Welcome " + name)

        name = input("Enter Visitor Name (type done to stop): ")

    print("Total Visitors Entered: " + str(count))
    print("Thank You!")

else:
    print("Locked after 3 wrong attempts")