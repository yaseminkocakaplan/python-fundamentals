user_number = int(input("Please enter a number between 1 and 25: "))

print(f"\nMultiplication table for {user_number}:")

for i in range(1, 25):
    result = user_number * i
    print(f"{user_number} x {i} = {result}")