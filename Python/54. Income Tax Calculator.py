# 54. Income Tax Calculator

print("Enter your annual income: ")
income = float(input())

if income <= 250000:
    tax = 0
elif income <= 500000:
    tax = (income - 250000) * 0.05
else:
    tax = (income - 500000) * 0.2

print(f"The income tax for an annual income of ${income} is: ${tax}")