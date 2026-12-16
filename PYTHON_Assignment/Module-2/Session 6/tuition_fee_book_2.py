students=["Rahul","Amit","Priya","Neha","Raj","Karan","Riya","Jay"]

status=["Paid","Pending","Paid","Pending","Paid","Paid","Pending","Paid"]

paid_status={}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

for name, value in paid_status.items():
    if value=="Pending":
        print(name)