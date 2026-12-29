# 98. Check Whether Two Strings Are Anagrams

string1 = input("Enter the first string: ")
string2 = input("Enter the second string: ")
# Normalize the strings by removing spaces and converting to lowercase
normalized_string1 = string1.replace(" ", "").lower()
normalized_string2 = string2.replace(" ", "").lower()
# Check if the sorted characters of both strings are equal
if sorted(normalized_string1) == sorted(normalized_string2):
    print(f'"{string1}" and "{string2}" are anagrams.')
else:
    print(f'"{string1}" and "{string2}" are not anagrams.')