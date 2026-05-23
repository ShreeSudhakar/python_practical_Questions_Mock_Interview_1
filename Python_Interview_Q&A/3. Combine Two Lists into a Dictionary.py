list1 = ['a', 'b', 'c']
list2 = [1, 2, 3]

dict1 = dict(zip(list1, list2))
print(dict1)
# Output: {'a': 1, 'b': 2, 'c': 3}


#Method 2: Dictionary Comprehension
dict2 = {list1[i]: list2[i] for i in range(len(list1))}
print(dict2)
# Output: {'a': 1, 'b': 2, 'c': 3}


#Method 3: Nested Loops with break (Traditional approach)
dict3 = {}
# Create copies if you don't want to mutate the original list2
l2_copy = list2.copy()

for key in list1:
    for value in l2_copy:
        dict3[key] = value
        l2_copy.remove(value)
        break # Exit the inner loop once a key-value pair is bound

print(dict3)
# Output: {'a': 1, 'b': 2, 'c': 3}