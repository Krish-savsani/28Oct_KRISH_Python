rooms={
"R101":{"occupant":"Rahul","rent":5000,"sharing":1},
"R102":{"occupant":"Amit","rent":4000,"sharing":2},
"R103":{"occupant":"Priya","rent":6000,"sharing":3},
"R104":{"occupant":None,"rent":4500,"sharing":1},
"R105":{"occupant":"Meera","rent":7000,"sharing":2},
"R106":{"occupant":"Jay","rent":9000,"sharing":3}
}
for room,details in rooms.items():
    occupant=details["occupant"] or "Vacant"
    print(room,occupant,details["rent"])