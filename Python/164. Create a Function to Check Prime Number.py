# 164. Create a Function to Check Prime Number

def is_prime(num):
    """
    This function checks whether a given number is prime or not.
    
    Parameters:
    num (int): The number to check.
    
    Returns:
    bool: True if the number is prime, False otherwise.
    """
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True