# 37. Calculate Discounted Price
print("Let's calculate the discounted price of an item")
original_price = float(input("Enter the original price of the item: "))
discount_percentage = float(input("Enter the discount percentage: "))
discount_amount = (discount_percentage / 100) * original_price
discounted_price = original_price - discount_amount
print(f"The discounted price of the item is: {discounted_price}")
print()