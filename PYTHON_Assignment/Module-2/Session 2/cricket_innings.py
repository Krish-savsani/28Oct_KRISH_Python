overs=[5,8,12,6,15,10,4,18,7,11,9,14,3,20,6,13,8,16,5,12]
total=0
count=0
for runs in overs:
    total+=runs
    if runs>=10:
        count+=1
print("Total Score:",total)
print("Overs with 10 or more runs:",count)