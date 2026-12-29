# 95. Find the Frequency of a Character

string = input("Enter a string: ")
character = input("Enter a character to find its frequency: ")
# Count the frequency of the character in the string
frequency = string.count(character)
print(f"The frequency of '{character}' in the string is: {frequency}")