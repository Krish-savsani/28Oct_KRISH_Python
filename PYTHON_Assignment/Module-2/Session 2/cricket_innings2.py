overs=[5,8,12,6,15,10,4,18,7,11,9,14,3,20,6,13,8,16,5,12]
for i in range(len(overs)):
    print("Over",i+1,":",overs[i],"runs")
highest=overs[0]
lowest=overs[0]
high_over=1
low_over=1
for i in range(len(overs)):
    if overs[i]>highest:
        highest=overs[i]
        high_over=i+1
    if overs[i]<lowest:
        lowest=overs[i]
        low_over=i+1
print("Highest Runs:",highest,"Over:",high_over)
print("Lowest Runs:",lowest,"Over:",low_over)