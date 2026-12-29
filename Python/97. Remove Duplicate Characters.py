# 97. Remove Duplicate Characters

string = input("Enter a string: ")
# Create an empty string to store the result
result = ""
# Iterate through each character in the input string
for char in string:
    # If the character is not already in the result string, add it
    if char not in result:
        result += char
# Print the string with duplicate characters removed
print(f"The string after removing duplicate characters is: '{result}'")