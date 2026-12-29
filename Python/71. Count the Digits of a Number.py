# 71. Count the Digits of a Number
n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    digit_count = len(str(n))
    print(f"The number of digits in {n} is: {digit_count}")