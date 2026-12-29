# 76. Check Armstrong Number

n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    order = len(str(n))
    sum_of_powers = sum(int(digit) ** order for digit in str(n))
    if sum_of_powers == n:
        print(f"{n} is an Armstrong number.")
    else:
        print(f"{n} is not an Armstrong number.")