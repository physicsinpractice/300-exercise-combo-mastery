# 73. Calculate the Product of Digits

n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    product = 1
    for digit in str(n):
        product *= int(digit)
    print(f"The product of digits in {n} is: {product}")