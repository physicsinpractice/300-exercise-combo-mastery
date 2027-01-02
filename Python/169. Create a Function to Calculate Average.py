# 169. Create a Function to Calculate Average

def calculate_average(numbers):
    """
    This function takes a list of numbers as input and returns their average.
    
    Parameters:
    numbers (list): A list of numbers.
    
    Returns:
    float: The average of the numbers in the list.
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

numbers = [float(x) for x in input("Enter a list of numbers separated by spaces: ").split()]
result = calculate_average(numbers)
print(f"The average of the numbers is: {result}")