# 173. Function with Arbitrary Positional Arguments (\*args)

def sum_numbers(*args):
    """
    This function takes an arbitrary number of positional arguments and returns their sum.
    
    Parameters:
    *args: An arbitrary number of positional arguments (numbers).
    
    Returns:
    float: The sum of the provided numbers.
    """
    return sum(args)
sum = sum_numbers(1, 2, 3, 4, 5)
print(f"The sum of the numbers is: {sum}")