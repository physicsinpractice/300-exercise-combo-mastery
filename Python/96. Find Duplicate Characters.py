# 96. Find Duplicate Characters

string = input("Enter a string: ")
# Create a dictionary to store the frequency of each character
char_frequency = {}
# Count the frequency of each character in the string
for char in string:
    if char in char_frequency:
        char_frequency[char] += 1
    else:
        char_frequency[char] = 1

# Find and print the duplicate characters
duplicate_chars = [char for char, freq in char_frequency.items() if freq > 1]
if duplicate_chars:
    print(f"The duplicate characters in the string are: {', '.join(duplicate_chars)}")
else:
    print("There are no duplicate characters in the string.")