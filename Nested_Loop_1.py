for x in range (4):
    for y in range (3):
        print (f"{x},{y}")
numbers=[5,2,5,2,2]
for x_count in numbers:
    print("*"* x_count)

#Maximum Number:
numbers=[3,6,2,8,4,10]
max=numbers[0]
for number in numbers:
    if number>max:
        max=number
print(max)
