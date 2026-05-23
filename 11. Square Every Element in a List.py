# Taking a list of numbers as input (separated by spaces)
user_input = input("Enter numbers separated by spaces: ")

# Convert the string input into a list of integers
nums = [int(x) for x in user_input.split()]

# Square every element in the list
squared = [x**2 for x in nums]

print(f"Original list: {nums}")
print(f"Squared list:  {squared}")