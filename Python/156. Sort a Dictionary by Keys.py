# 156. Sort a Dictionary by Keys

my_dict = {
    "banana": 3,
    "apple": 5,
    "orange": 2,
    "grape": 4
}

sorted_dict = {}

for key in sorted(my_dict):
    sorted_dict[key] = my_dict[key]

print(sorted_dict)