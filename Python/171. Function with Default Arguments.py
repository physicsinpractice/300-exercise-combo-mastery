# 171. Function with Default Arguments

def greet(name, greeting="Hello"):
    """
    This function greets a person with a given greeting.
    
    Parameters:
    name (str): The name of the person to greet.
    greeting (str): The greeting message. Default is "Hello".
    
    Returns:
    str: A greeting message.
    """
    return f"{greeting}, {name}!"
name = input("Enter your name: ")
result = greet(name)
print(result)