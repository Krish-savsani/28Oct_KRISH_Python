members=[
["Rahul",22,"Ahmedabad",1500,True],
["Amit",25,"Ahmedabad",1800,True],
["Priya",21,"Surat",1200,True],
["Neha",24,"Ahmedabad",1600,True],
["Jay",23,"Rajkot",1400,True],
["Meera",26,"Ahmedabad",2000,True]
]
while True:
    print("1 Show all")
    print("2 Update fee by name")
    print("3 Remove by name")
    print("4 Exit")
    choice=input("Enter choice: ")
    if choice=="1":
        for i in members:
            print(i)
    elif choice=="2":
        name=input("Enter member name: ")
        found=False
        for i in range(len(members)):
            if members[i][0]==name:
                members[i][3]=1800
                print("Fee Updated")
                found=True
                break
        if found==False:
            print("Member not found")
    elif choice=="3":
        name=input("Enter member name: ")
        found=False
        for i in range(len(members)):
            if members[i][0]==name:
                members.pop(i)
                print("Member Removed")
                found=True
                break
        if found==False:
            print("Member not found")
    elif choice=="4":
        break
    else:
        print("Invalid choice")