students={}
def student():
    id=input("Enter ID: ")
    name=input("Enter Name: ")

    students[id]={"id":id,"name":name}

n=int(input("Enter student of number:  "))

for i in range(n):
    student()

print(students)