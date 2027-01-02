# 174. Function with Arbitrary Keyword Arguments (\*\*kwargs)

def display_info(**kwargs):
    """
    This function takes an arbitrary number of keyword arguments and displays them.
    
    Parameters:
    **kwargs: An arbitrary number of keyword arguments.
    
    Returns:
    None
    """
    for key, value in kwargs.items():
        print(f"{key}: {value}")
display_info(name="Alice", age=30, city="New York")
