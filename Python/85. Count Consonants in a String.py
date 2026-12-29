# 85. Count Consonants in a String

string = input("Enter a string: ")
# Define consonants (both uppercase and lowercase)
consonants = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
# Count the number of consonants in the string
count = sum(1 for char in string if char in consonants)
print(f"The number of consonants in the string is: {count}")