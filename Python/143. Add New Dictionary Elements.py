# 143. Add New Dictionary Elements


first_dict = {
    "first" : "1st",
    "second" : "2nd",
    "third" : "3rd"
}

second_dict = {
    "fourth" : "4th"    
}

first_dict.update(second_dict)

print(f"Final dict {first_dict}")