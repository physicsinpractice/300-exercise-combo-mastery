# 114. Find the Frequency of Each Element

numbers = [1, 2, 2, 3, 3, 3]
# Find the frequency of each element in the list
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("The frequency of each element in the list is:", frequency)