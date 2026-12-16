members=[
["Rahul",22,"Ahmedabad",1500,True],
["Amit",25,"Ahmedabad",1800,False],
["Priya",21,"Surat",1200,True],
["Neha",24,"Ahmedabad",1600,False],
["Jay",23,"Rajkot",1400,True],
["Meera",26,"Ahmedabad",2000,False]
]
for i in members[:]:
    if i[4]==False:
        members.remove(i)
        print("Removed:",i)
removed=members.pop(0)
print("Removed:",removed)
print(members)