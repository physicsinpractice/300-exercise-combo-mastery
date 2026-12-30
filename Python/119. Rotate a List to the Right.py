# 119. Rotate a List to the Right

def rotate_right(lst, n):
    # Rotate the list to the right by n positions
    return lst[-n:] + lst[:-n]

# Example usage
my_list = [1, 2, 3, 4, 5]
rotated_list = rotate_right(my_list, 2)
print("The list rotated to the right by 2 positions is:", rotated_list)