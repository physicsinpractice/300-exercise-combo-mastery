# 67. Calculate the Sum of First N Natural Numbers

n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    total_sum = n * (n + 1) // 2
    print(f"The sum of the first {n} natural numbers is: {total_sum}")
    