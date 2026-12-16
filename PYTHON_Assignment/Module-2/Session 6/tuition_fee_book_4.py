students=["Rahul","Amit","Priya","Neha","Raj","Karan","Riya","Jay"]

fees=[1000,1200,1500,1800,2000,2200,900,1300]

def lists_to_dict(keys, values):
    if len(keys)!=len(values):
        print("Lists differ in length")
        return {}

    return dict(zip(keys,values))

ledger=lists_to_dict(students,fees)

print(ledger)

print(lists_to_dict(students,fees[:7]))