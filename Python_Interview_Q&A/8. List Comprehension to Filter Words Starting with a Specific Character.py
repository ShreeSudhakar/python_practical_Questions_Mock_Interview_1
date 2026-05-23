words = ['india', 'is', 'my', 'country']

# Single line list comprehension using the .startswith() string method
filtered_words = [word for word in words if word.startswith('i')]

print(filtered_words)
# Output: ['india', 'is']