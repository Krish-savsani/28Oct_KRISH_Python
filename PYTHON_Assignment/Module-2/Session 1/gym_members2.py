members=[
["Rahul",22,"Ahmedabad",1500,True],
["Amit",25,"Ahmedabad",1800,True],
["Priya",21,"Surat",1200,True],
["Neha",24,"Ahmedabad",1600,True],
["Jay",23,"Rajkot",1400,True],
["Meera",26,"Ahmedabad",2000,True]
]
for i in range(len(members)):
    if members[i][2]=="Ahmedabad":
        members[i][3]+=200
members[2][2]="Rajkot"
members[3][4]=False
print(members)