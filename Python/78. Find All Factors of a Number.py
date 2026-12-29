# 78. Find All Factors of a Number
n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    factors = []
    for i in range(1, n + 1):
        if n % i == 0:
            factors.append(i)
    print(f"The factors of {n} are: {factors}")