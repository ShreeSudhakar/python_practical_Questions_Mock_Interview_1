string = "india"

# 1. Negative indexing (gets the last character)
print(string[-1])
# Output: 'a'

# 2. Slicing up to the last character (omits the last index)
print(string[:-1])
# Output: 'indi'

# 3. Step slicing with a negative step (reverses the string)
print(string[::-1])
# Output: 'aidni'