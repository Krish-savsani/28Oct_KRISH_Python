distance = float(input("Enter Journey Distance (km): "))

travel_class = input("Enter Travel Class (SL, 3A, 2A): ")

if travel_class == "SL":
    fare = distance * 0.80
    print("Sleeper Class Fare: " + str(fare))

elif travel_class == "3A":
    fare = distance * 2.10
    print("3A Class Fare: " + str(fare))

elif travel_class == "2A":
    fare = distance * 3.00
    print("2A Class Fare: " + str(fare))

else:
    print("Invalid Travel Class!")