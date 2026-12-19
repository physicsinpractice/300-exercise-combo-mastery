# 47. Check Whether a Number Is Divisible by 3 and 5

print("Enter a number: ")
number = int(input())
if number % 3 == 0 and number % 5 == 0:
    print(f"{number} is divisible by both 3 and 5.")
else:
    print(f"{number} is not divisible by both 3 and 5.")
print()