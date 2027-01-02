# 166. Create a Function to Reverse a String

def reverse_string(s):
    """
    This function takes a string as input and returns the reversed string.
    
    Parameters:
    s (str): The string to reverse.
    
    Returns:
    str: The reversed string.
    """
    return s[::-1]
s = input("Enter a string to reverse: ")
result = reverse_string(s)
print(f"The reversed string is: {result}")