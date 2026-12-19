# 35. Evaluate a Mathematical Expression

print("Let's evaluate a mathematical expression")
expression = input("Enter a mathematical expression (e.g., 2 + 3 * 4): ")
try:
    result = eval(expression)
    print(f"The result of the expression '{expression}' is {result}.")
except Exception as e:
    print(f"Error evaluating the expression: {e}")