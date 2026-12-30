# 113. Count Even and Odd Elements

numbers = [1, 2, 3, 4, 5]
# Count even and odd elements in the list
even_count = sum(1 for num in numbers if num % 2 == 0)
odd_count = sum(1 for num in numbers if num % 2 != 0)
print("The count of even elements in the list is:", even_count)
print("The count of odd elements in the list is:", odd_count)