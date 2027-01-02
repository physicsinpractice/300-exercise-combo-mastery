# 167. Create a Function to Check Palindrome

def is_palindrome(s):
    """
    This function checks whether a given string is a palindrome or not.
    
    Parameters:
    s (str): The string to check.
    
    Returns:
    bool: True if the string is a palindrome, False otherwise.
    """
    # Remove spaces and convert to lowercase for uniformity
    s = s.replace(" ", "").lower()
    return s == s[::-1]

s = input("Enter a string to check if it's a palindrome: ")
result = is_palindrome(s)
print(f"The string '{s}' is {'a palindrome' if result else 'not a palindrome'}.")