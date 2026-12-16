students=["Rahul","Amit","Priya","Neha","Raj","Karan","Riya","Jay"]

fees=[1000,1200,1500,1800,2000,2200,900,1300]

status=["Paid","Pending","Paid","Pending","Paid","Paid","Pending","Paid"]

fee_book = dict(zip(students, fees))

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

ledger = {}

for name, fee in fee_book.items():
    ledger[name]={"fee": fee,"status":paid_status[name]}

total_pending = 0
paid_count = 0

for name, data in ledger.items():
    if data["status"]=="Pending":
        total_pending+=data["fee"]
    else:
        paid_count += 1

print("Total Pending Amount:",total_pending)
print("Students Paid:",paid_count)