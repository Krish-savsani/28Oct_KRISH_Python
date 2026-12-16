items=["Rice","Wheat","Sugar","Oil","Milk","Tea","Salt","Soap"]
prices=[60,45,50,112.75,30,150,25,40]
qty=[2,3,2,2,5,1,3,2]

for name,price,q in zip(items,prices,qty):
    amount=round(price*q,2)
    print(name,price,q,amount)