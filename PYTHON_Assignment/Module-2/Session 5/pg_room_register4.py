rooms={
"R101":{"occupant":"Rahul","rent":5000,"sharing":1,"meals":{"breakfast":True,"lunch":True,"dinner":True}},
"R102":{"occupant":"Amit","rent":4000,"sharing":2,"meals":{"breakfast":True,"lunch":False,"dinner":True}},
"R103":{"occupant":"Meera","rent":6000,"sharing":3,"meals":{"breakfast":False,"lunch":True,"dinner":True}},
"R104":{"occupant":None,"rent":4500,"sharing":1,"meals":{"breakfast":True,"lunch":True,"dinner":True}},
"R105":{"occupant":"Meera","rent":7000,"sharing":2,"meals":{"breakfast":True,"lunch":True,"dinner":False}},
"R106":{"occupant":"Jay","rent":9000,"sharing":3,"meals":{"breakfast":False,"lunch":False,"dinner":True}}
}
room=input("Enter room number: ")
if room in rooms:
    details=rooms[room]
    if details["occupant"] is None:
        print("Vacant")
    else:
        meals=details["meals"]
        bill=details["rent"]
        if meals["breakfast"]:
            bill+=30*30
        if meals["lunch"]:
            bill+=60*30
        if meals["dinner"]:
            bill+=60*30
        print("Occupant:",details["occupant"])
        print("Monthly Bill:",bill)
else:
    print("Room not found")