# 77. Generate Fibonacci Series
n = int(input("Enter the number of terms for the Fibonacci series: "))
if n <= 0:
    print("Please enter a positive integer.")
else:
    fib_series = []
    a, b = 0, 1
    for _ in range(n):
        fib_series.append(a)
        a, b = b, a + b
    print(f"The first {n} terms of the Fibonacci series are: {fib_series}")