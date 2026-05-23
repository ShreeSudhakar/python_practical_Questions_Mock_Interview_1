list1 = ['my', 'name']
list2 = ['is', 'john']

# Method A: Combine using the '+' operator
list3 = list1 + list2

# Method B: Combine using the extend() method
# list1.extend(list2)  # This modifies list1 directly

# Convert the combined list into a single space-separated string
result = " ".join(list3)
print(result)
# Output: "my name is john"