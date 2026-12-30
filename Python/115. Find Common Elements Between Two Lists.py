# 115. Find Common Elements Between Two Lists

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
# Find common elements between two lists
common_elements = list(set(list1) & set(list2))

print("The common elements between the two lists are:", common_elements)