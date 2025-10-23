prime=int(input("Enter the number for checking the prime numbers:"))
if prime>1:
    for i in range(2,(prime%2)+1):
     if (prime%i)==0:
        print("{} is not a prime number".format(prime))
        exit()
    print("{} is  a prime number".format(prime))
else:
    print("{} is not a prime number".format(prime))


