# 53. Electricity Bill Calculator

print("Enter the number of units consumed: ")
units = int(input())
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + (units - 100) * 7
else:
    bill = (100 * 5) + (100 * 7) + (units - 200) * 10

print(f"The electricity bill for {units} units is: ${bill}")