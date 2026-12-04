fee = 1500
rate = 5.5
gym_name = "Fitness Club"
is_open = True
workouts = ["Running", "Yoga", "Cycling"]

trainer = {
    "name": "Krish",
    "age": 20
}

print("Fee Type:", type(fee))
print("Rate Type:", type(rate))
print("Gym Name Type:", type(gym_name))
print("Open Flag Type:", type(is_open))
print("Workouts Type:", type(workouts))
print("Trainer Type:", type(trainer))

fee_copy = fee

print("Original Fee ID:", id(fee))
print("Copy Fee ID:", id(fee_copy))

fee_copy = 2000

print("After Changing fee_copy:")
print("Original Fee ID:", id(fee))
print("Copy Fee ID:", id(fee_copy))

print("Original Fee:", fee)
print("Copy Fee:", fee_copy)