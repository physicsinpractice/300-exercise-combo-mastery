# 158. Invert Dictionary Keys and Values

my_dict = {
    "apple": 1,
    "banana": 2,
    "orange": 3
}

inverted_dict = {}

for key, value in my_dict.items():
    inverted_dict[value] = key

print(inverted_dict)