# 163. Create a Function to Check Even or Odd

def check_even_odd(num):
    """
    This function checks whether a given number is even or odd.
    
    Parameters:
    num (int): The number to check.
    
    Returns:
    str: A message indicating whether the number is even or odd.
    """
    if num % 2 == 0:
        return f"{num} is an even number."
    else:
        return f"{num} is an odd number."
num = int(input("Enter a number: "))
result = check_even_odd(num)
print(result)