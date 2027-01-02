# 157. Sort a Dictionary by Values

my_dict = {
    "banana": 3,
    "apple": 5,
    "orange": 2,
    "grape": 4
}

sorted_dict = {}

for key, value in sorted(my_dict.items(), key=lambda item: item[1]):
    sorted_dict[key] = value

print(sorted_dict)