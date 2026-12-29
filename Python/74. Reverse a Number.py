# 74. Reverse a Number
n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    reversed_number = int(str(n)[::-1])
    print(f"The reverse of {n} is: {reversed_number}")