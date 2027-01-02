# 152. Find the Key with the Maximum Value

my_dict = {
    "f": 1,
    "g": 2,
    "h": 5
}

max_key = list(my_dict.keys())[0]
max_value = my_dict[max_key]

for key, value in my_dict.items():
    if value > max_value:
        max_value = value
        max_key = key

print("Maximum key:", max_key)
print("Maximum value:", max_value)