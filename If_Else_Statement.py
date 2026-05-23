is_hot =False
is_cold=False

if is_hot:
    print("It's a Hot Day")
    print("Drink plenty of water")
elif is_cold:
    print("Its a Cold Day")
    print("Wear warmer clothes")
else:
    print("It's a Lovely Day")
print("Enjoy your day")

#one example:
price=1000000
is_good_credit=True

if is_good_credit:
    down_payment=0.1*price
else:
    down_payment = 0.2 * price
print(f"down_payment : ${down_payment}")
