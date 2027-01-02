# 162. Create a Function to Find the Square of a Number

def square_number(num):
    return num * num
num = float(input("Enter a number: "))
result = square_number(num)
print(f"The square of {num} is: {result}")