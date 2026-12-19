# 43. Find the Largest of Two Numbers

print("Enter first number: ")
first_number = float(input())
print("Enter second number: ")
second_number = float(input())

if first_number > second_number:
    print(f"{first_number} is the largest number.")
elif second_number > first_number:
    print(f"{second_number} is the largest number.")
else:
    print("Both numbers are equal.")
print()