# 118. Rotate a List to the Left

def rotate_left(lst, n):
    # Rotate the list to the left by n positions
    return lst[n:] + lst[:n]

# Example usage
my_list = [1, 2, 3, 4, 5]
rotated_list = rotate_left(my_list, 2)
print("The list rotated to the left by 2 positions is:", rotated_list)