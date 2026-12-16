items=["Rice","Wheat","Sugar","Oil","Milk","Tea","Salt","Soap"]
prices=[60,45,50,112.75,30,150,25,40]
qty=[2,3,2,2,5,1,3,2]
line_totals=[]
total=0
total_gst=0
for name,price,q in zip(items,prices,qty):
    amount=round(price*q,2)
    gst=round(amount*0.05,2)
    final_amount=round(amount+gst,2)
    line_totals.append(final_amount)
    total+=final_amount
    total_gst+=gst

print(name,final_amount)
print("Bill Total:",round(total,2))
print("Total GST:",round(total_gst,2))

costliest=list(zip(line_totals,items))
costliest=sorted(costliest,reverse=True)

print("Top 3 Costliest Items:")

for amount,name in costliest[:3]:
    print(name,amount)
premium_items=[]

for name,price in zip(items,prices):
    if price>100:
        premium_items.append(name)
premium_items.sort()

print("Premium Items:",premium_items)