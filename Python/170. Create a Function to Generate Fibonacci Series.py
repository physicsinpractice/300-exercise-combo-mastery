# 170. Create a Function to Generate Fibonacci Series

def fibonacci_series(n):
    """
    This function generates the Fibonacci series up to the nth term.
    
    Parameters:
    n (int): The number of terms in the Fibonacci series to generate.
    
    Returns:
    list: A list containing the Fibonacci series up to the nth term.
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_series = [0, 1]
    for i in range(2, n):
        next_term = fib_series[i - 1] + fib_series[i - 2]
        fib_series.append(next_term)
    
    return fib_series
n = int(input("Enter the number of terms for the Fibonacci series: "))
result = fibonacci_series(n)
print(f"The Fibonacci series up to {n} terms is: {result}")