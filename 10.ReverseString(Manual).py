def reverse_manual(s):
    rev = ""
    for char in s:
        rev = char + rev
    return rev

print(reverse_manual("Python"))