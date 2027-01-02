# 153. Find the Key with the Minimum Value

my_dict = {
    "f": 1,
    "g": 2,
    "h": 5
}

min_key = list(my_dict.keys())[0]
min_value = my_dict[min_key]

for key, value in my_dict.items():
    if value < min_value:
        min_value = value
        min_key = key

print("Key with minimum value:", min_key)
print("Minimum value:", min_value)