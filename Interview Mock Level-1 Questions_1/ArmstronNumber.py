num = input("Enter a number: ")
order = len(num)
sum = sum(int(digit)**order for digit in num)

if int(num) == sum:
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")