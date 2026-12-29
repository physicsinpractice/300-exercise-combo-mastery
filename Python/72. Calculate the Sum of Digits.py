# 72. Calculate the Sum of Digits
n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    digit_sum = sum(int(digit) for digit in str(n))
    print(f"The sum of digits in {n} is: {digit_sum}")