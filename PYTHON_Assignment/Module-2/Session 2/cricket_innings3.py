overs=[5,8,12,6,15,10,4,18,7,11,9,14,3,20,6,13,8,16,5,12]
cumulative=[]
for i in range(len(overs)):
    if i==0:
        cumulative.append(overs[i])
    else:
        cumulative.append(cumulative[i-1]+overs[i])
for i in range(len(overs)):
    print("Over",i+1,"Runs:",overs[i],"Total:",cumulative[i])