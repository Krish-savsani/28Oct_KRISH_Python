routes=(
("Gujarat Express","Ahmedabad","Mumbai","06:00",530,True),
("Saurashtra Express","Rajkot","Mumbai","08:30",650,False),
("Shatabdi Express","Ahmedabad","Vadodara","09:00",100,True),
("Intercity Express","Surat","Ahmedabad","10:30",260,False),
("Rajdhani Express","Mumbai","Delhi","16:00",1380,True),
("Duronto Express","Surat","Delhi","20:00",1150,False)
)
for route in routes:
    print("Train:",route[0],"From:",route[1],"To:",route[2],"Time:",route[3],"Distance:",route[4],"AC:",route[5])