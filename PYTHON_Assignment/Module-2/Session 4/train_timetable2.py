routes=(
("Gujarat Express","Ahmedabad","Mumbai","06:00",530,True),
("Saurashtra Express","Rajkot","Mumbai","08:30",650,False),
("Shatabdi Express","Ahmedabad","Vadodara","09:00",100,True),
("Intercity Express","Surat","Ahmedabad","10:30",260,False),
("Rajdhani Express","Mumbai","Delhi","16:00",1380,True),
("Duronto Express","Surat","Delhi","20:00",1150,False)
)
for route in routes:

 print("Cities:",route[1:3])
print("Last Two Fields:",route[-2:])
print("First Three Routes:")
print(routes[:3])
print("Every Second Route:")
print(routes[::2])