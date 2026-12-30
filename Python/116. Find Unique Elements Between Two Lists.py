# 116. Find Unique Elements Between Two Lists

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
# Find unique elements between two lists
unique_elements = list(set(list1) ^ set(list2))
print("The unique elements between the two lists are:", unique_elements)