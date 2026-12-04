students={}

n=int(input("Enter number of students:"))

for i in range(n):
    id=int(input("Enter ID:"))
    name=input("Enter Name:")
    sub=input("Enter Subject:")

students[id] = {
        "name": name,
        "sub": sub
    }

print("Student Details:")
print(students)