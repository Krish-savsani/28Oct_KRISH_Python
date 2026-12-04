distance = float(input("Enter Distance (km): "))
travel_class = input("Enter Class (SL, 3A, 2A): ")
age = int(input("Enter Passenger Age: "))

if distance <= 0:
    print("Error: Distance must be greater than 0.")

elif distance > 3000:
    print("Error: Distance cannot exceed 3000 km.")

elif age < 1:
    print("Error: Age must be at least 1.")

elif age > 120:
    print("Error: Age cannot exceed 120.")

elif travel_class == "SL":

    base_fare = distance * 0.80

    if age >= 60:
        concession = base_fare * 40 / 100

    elif age < 12:
        concession = base_fare * 50 / 100

    else:
        concession = 0

    final_fare = base_fare - concession

    print("\n\"RAILWAY TICKET\"")
    print("--------------------------")
    print("Class: " + travel_class)
    print("Distance: " + str(distance) + " km")
    print("Age: " + str(age))
    print("Base Fare: Rs. " + str(base_fare))
    print("Concession: Rs. " + str(concession))
    print("Final Fare: Rs. " + str(final_fare))
    print("--------------------------")

elif travel_class == "3A":

    base_fare = distance * 2.10
    concession = 0
    final_fare = base_fare

    print("\n\"RAILWAY TICKET\"")
    print("--------------------------")
    print("Class: " + travel_class)
    print("Distance: " + str(distance) + " km")
    print("Age: " + str(age))
    print("Base Fare: Rs. " + str(base_fare))
    print("Concession: Rs. " + str(concession))
    print("Final Fare: Rs. " + str(final_fare))
    print("--------------------------")

elif travel_class == "2A":

    base_fare = distance * 3.00
    concession = 0
    final_fare = base_fare

    print("\n\"RAILWAY TICKET\"")
    print("--------------------------")
    print("Class: " + travel_class)
    print("Distance: " + str(distance) + " km")
    print("Age: " + str(age))
    print("Base Fare: Rs. " + str(base_fare))
    print("Concession: Rs. " + str(concession))
    print("Final Fare: Rs. " + str(final_fare))

    print("--------------------------")

else:
    print("Error: Invalid Travel Class!")