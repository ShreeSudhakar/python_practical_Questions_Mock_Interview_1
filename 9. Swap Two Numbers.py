
# Taking input from the user
x = input("Enter the first value (x): ")
y = input("Enter the second value (y): ")

print(f"Before swap: x = {x}, y = {y}")

# Pythonic swap logic
x, y = y, x

print(f"After swap:  x = {x}, y = {y}")