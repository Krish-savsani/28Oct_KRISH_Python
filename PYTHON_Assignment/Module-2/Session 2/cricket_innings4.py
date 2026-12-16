def check_score(overs):
    cumulative=[]
    for i in range(len(overs)):
        if i==0:
            cumulative.append(overs[i])
        else:
            cumulative.append(cumulative[i-1]+overs[i])
    for target in [50,100,150]:
        found=False
        for i in range(len(overs)):
            if cumulative[i]>=target:
                print(target,"reached in over",i+1)
                found=True
                break
        if found==False:
            print(target,"not reached")
overs=[5,8,12,6,15,10,4,18,7,11,9,14,3,20,6,13,8,16,5,12]
print("20 Overs:")
check_score(overs)
overs2=[5,8,12,6,15,10,4,18]
print("8 Overs:")
check_score(overs2)