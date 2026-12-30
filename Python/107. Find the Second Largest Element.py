# 107. Find the Second Largest Element

numbers = [1, 2, 3, 4, 5]
# Find the second largest element in the list
numbers.sort(reverse=True)
second_largest = numbers[1]
print("The second largest element in the list is:", second_largest)