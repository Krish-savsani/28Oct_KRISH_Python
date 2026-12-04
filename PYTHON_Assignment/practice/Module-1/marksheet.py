s1=int(input("Enter a mark s1:"))
s2=int(input("Enter a mark s2:"))
s3=int(input("Enter a mark s3:"))
s4=int(input("Enter a mark s4:"))

total=s1+s2+s3+s4
pr=total/4

print("Total:",total)
print("PR:",pr)

if pr>=70:
    print("result:A+")
elif pr>60:
    print("result:A")
elif pr>50:
    print("result:B")
elif pr>40:
    print("result:c")
else:
    print("FAIL")
