# 42. Check Positive, Negative or Zero

print("Enter a number: ")
number = float(input())
if number > 0:
    print(f"{number} is a positive number.")
elif number < 0:
    print(f"{number} is a negative number.")
else:
    print(f"{number} is zero.")
print()