students=["Rahul","Amit","Priya","Neha","Raj","Karan","Riya","Jay"]

fees=[1000,1200,1500,1800,2000,2200,900,1300]

fee_book=dict(zip(students, fees))

for name,fee in fee_book.items():
    print(name,fee)