import math

x=int(input("Enter x: "))
y=int(input("Enter y: "))

distance=math.sqrt(x*x + y*y)

distance=round(distance, 1)

print("Distance:",distance,"km")

if distance<=5:
    print("Free delivery")
else:
    print("Delivery charge applicable")