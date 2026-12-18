# 22. Find the Quotient and Remainder

print("Let's find out Quotient and Remainder")
print()
dividend = float(input("Enter dividend: "))
divisor = float(input("Enter divisor: "))
quotient = dividend // divisor # Floor Division with // , where normal division can be done with just single slash /
print("Quotient:", quotient)
remainder = dividend % divisor
print("Remainder:", remainder)
