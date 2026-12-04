stdata={'id':101,
        'name':'krish',
        'sub':'python'}

"""print(stdata)
print(stdata['name'])
print(stdata.get('sub'))
print(stdata.keys())
print(stdata.values())
print(len(stdata))"""

print(stdata)

'''for i in stdata:
    print(i)'''

'''for i in stdata.values():
    print(i)'''

'''for i in stdata.items():
    print(i)'''

#stdata['id']=102
#stdata['city']='rajkot'
#stdata.pop('sub')
#stdata.clear()
#del stdata
#print(stdata)

'''newdata=stdata.copy()
print(newdata)'''

if 'name' in stdata:
    print("Yes...")
else:
    print("Noo...")