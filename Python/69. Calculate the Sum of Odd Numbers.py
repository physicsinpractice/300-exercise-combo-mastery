# 69. Calculate the Sum of Odd Numbers

n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    total_sum = sum(i for i in range(1, n + 1) if i % 2 != 0)
    print(f"The sum of odd numbers from 1 to {n} is: {total_sum}")

