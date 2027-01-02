# 168. Create a Function to Find the Largest Number

def find_largest(num1, num2, num3):
    """
    This function takes three numbers as input and returns the largest number among them.
    
    Parameters:
    num1 (float): The first number.
    num2 (float): The second number.
    num3 (float): The third number.
    
    Returns:
    float: The largest number among num1, num2, and num3.
    """
    return max(num1, num2, num3)
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))