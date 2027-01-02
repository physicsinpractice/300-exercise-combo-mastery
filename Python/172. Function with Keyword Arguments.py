# 172. Function with Keyword Arguments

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
greeting = input("Enter a greeting (or press Enter for default): ")

if greeting:
    result = greet(name=name, greeting=greeting)
else:
    result = greet(name=name)

print(result)