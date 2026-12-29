# 87. Count Digits in a String

string = input("Enter a string: ")
# Count the number of digits in the string
count = sum(1 for char in string if char.isdigit())
print(f"The number of digits in the string is: {count}")
