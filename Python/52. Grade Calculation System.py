# 52. Grade Calculation System

print("Enter marks for five subjects (out of 100):")
marks = []
for i in range(5):
    mark = float(input(f"Subject {i+1}: "))
    marks.append(mark)

total = sum(marks)
average = total / 5

if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
else:
    grade = "B"

print(f"Total marks: {total}")
print(f"Average marks: {average}")
print(f"Grade: {grade}")