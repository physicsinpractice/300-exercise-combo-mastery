# 120. Separate Positive and Negative Numbers

numbers = [10, -5, 20, -8, 0, 15, -3]

positive = []
negative = []
zero = []

for num in numbers:
    if num > 0:
        positive.append(num)
    elif num < 0:
        negative.append(num)
    else:
        zero.append(num)

print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zero:", zero)