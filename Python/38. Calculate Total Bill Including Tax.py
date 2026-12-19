# 38. Calculate Total Bill Including Tax
print("Let's calculate the total bill including tax")
bill_amount = float(input("Enter the bill amount: "))
tax_percentage = float(input("Enter the tax percentage: "))
tax_amount = (tax_percentage / 100) * bill_amount
total_bill = bill_amount + tax_amount
print(f"The total bill amount including {tax_percentage}% tax is: {total_bill}")
print()