# 50. Check Vowel or Consonant

letter = input("Enter a letter: ")
lower = letter.lower()
if lower in "aeiou":
    print(f"The letter '{letter}' is a vowel")
else:
    print(f"The letter '{letter}' is a consonant")
print()