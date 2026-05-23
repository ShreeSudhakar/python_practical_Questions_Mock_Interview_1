my_list = ['india', 'is', 'my', 'country']

# Flatten the list into a single string
combined_str = "".join(my_list)

duplicates = []
for char in combined_str:
    # Check if character appears more than once and isn't already captured
    if combined_str.count(char) > 1 and char not in duplicates:
        duplicates.append(char)

#print(duplicates)
# Output: ['i', 'n', 'y']
print(*duplicates)

