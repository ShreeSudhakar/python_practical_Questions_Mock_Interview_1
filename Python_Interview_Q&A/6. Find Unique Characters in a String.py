string = "test"
unique = []

for char in string:
    # Filter for items with a frequency exactly equal to 1
    if string.count(char) == 1 and char not in unique:
        unique.append(char)

print(unique)
# Output: ['e', 's']