# 59. Check Whether Three Numbers Form a Pythagorean Triplet

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
c = float(input("Enter the third number: "))

if a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2:
    print("The three numbers form a Pythagorean triplet.")
else:
    print("The three numbers do not form a Pythagorean triplet.")