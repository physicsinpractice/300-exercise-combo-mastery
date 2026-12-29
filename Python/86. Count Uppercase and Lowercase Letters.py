# 86. Count Uppercase and Lowercase Letters

string = input("Enter a string: ")
uppercase_count = sum(1 for char in string if char.isupper())
lowercase_count = sum(1 for char in string if char.islower())
print(f"The number of uppercase letters in the string is: {uppercase_count}")
print(f"The number of lowercase letters in the string is: {lowercase_count}")