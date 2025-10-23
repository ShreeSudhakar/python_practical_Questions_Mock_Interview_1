
s=input("Enter the input for checking palindrome:")
reverse=s[::-1]
if s==reverse:
    print(f"Yes {s} is a palindrome")
else:
    print(f"No {s} is not a palindrome ")