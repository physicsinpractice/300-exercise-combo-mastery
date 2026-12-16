# 21. Arithmetic Operations Calculator
print("Welcome to the Arithmetic Operations Calculator!")
print("Please enter two numbers and an operator (+, -, *, /):")

# Get user input
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("Enter the operator (+, -, *, /): ")

# Perform the calculation
if operator == "+":
	result = num1 + num2
elif operator == "-":
	result = num1 - num2
elif operator == "*":
	result = num1 * num2
elif operator == "/":
	result = num1 / num2
else:
	print("Invalid operator!")
	exit()
print(f"The result of {num1} {operator} {num2} is: {result}")
