# 45. Find the Smallest of Three Numbers

print("Enter first number: ")
first_number = float(input())
print("Enter second number: ")
second_number = float(input())
print("Enter third number: ")
third_number = float(input())

if first_number < second_number and first_number < third_number:
    print(f"{first_number} is the smallest number.")
elif second_number < first_number and second_number < third_number:
    print(f"{second_number} is the smallest number.")
elif third_number < first_number and third_number < second_number:
    print(f"{third_number} is the smallest number.")
else:
    print("All numbers are equal.")
print()