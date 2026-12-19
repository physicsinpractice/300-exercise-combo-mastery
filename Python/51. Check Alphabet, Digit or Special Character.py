# 51. Check Alphabet, Digit or Special Character

print("Enter a character: ")
char = input()
if char.isalpha():
    print(f"The character '{char}' is an alphabet.")
elif char.isdigit():
    print(f"The character '{char}' is a digit.")
else:
    print(f"The character '{char}' is a special character.")
print()