routes=(
("Gujarat Express","Ahmedabad","Mumbai","06:00",530,True),
("Saurashtra Express","Rajkot","Mumbai","08:30",650,False),
("Shatabdi Express","Ahmedabad","Vadodara","09:00",100,True),
("Intercity Express","Surat","Ahmedabad","10:30",260,False),
("Rajdhani Express","Mumbai","Delhi","16:00",1380,True),
("Duronto Express","Surat","Delhi","20:00",1150,False)
)
def reschedule(routes,index,new_time):
    if index<0 or index>=len(routes):
        print("Invalid route number")
        return routes
    new_routes=list(routes)
    route=list(new_routes[index])
    route[3]=new_time
    new_routes[index]=tuple(route)
    return tuple(new_routes)

def fare(route):
    if route[5]==True:
        return round(route[4]*2.10,2)
    else:
        return round(route[4]*1.20,2)

print("Train Fare Table:")

for route in routes:
    print(route[0],route[1],route[2],"₹",fare(route))
print("Reschedule Index 2:")
new_routes=reschedule(routes,2,"11:00")
print(new_routes)
print("Reschedule Index 8:")
new_routes=reschedule(routes,8,"12:00")
print(new_routes)