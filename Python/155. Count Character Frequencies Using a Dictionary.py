# 155. Count Character Frequencies Using a Dictionary

my_string = "banana"

char_count = {}

for char in my_string:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

print(char_count)