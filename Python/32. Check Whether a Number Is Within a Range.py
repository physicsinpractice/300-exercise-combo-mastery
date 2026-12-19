# 32. Check Whether a Number Is Within a Range

print("Let's check whether a number is within a range")
num = float(input("Enter a number: "))
lower_bound = float(input("Enter the lower bound of the range: "))
upper_bound = float(input("Enter the upper bound of the range: "))

if lower_bound <= num <= upper_bound:
    print(f"The number {num} is within the range [{lower_bound}, {upper_bound}].")
else:
    print(f"The number {num} is not within the range [{lower_bound}, {upper_bound}].")
print()